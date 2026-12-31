#!/usr/bin/env python3
"""Inspect a Windows PE executable without any third-party package (stdlib only).

Usage:
    python3 inspect_exe.py <app.exe> [--ico assets/icon.ico] [--expect-version 1.2.3]
                           [--forbid localhost --forbid http://dev.example ...] [--json]

Reports: machine (x64/arm64/x86), subsystem (GUI vs CONSOLE), the version-info string table
(FileVersion, ProductVersion, ProductName, FileDescription, CompanyName, LegalCopyright,
OriginalFilename), the icon sizes embedded as RT_GROUP_ICON/RT_ICON, whether each embedded icon is
byte-identical to the matching entry of --ico, whether an Authenticode signature is present, the file
size, and how often each --forbid string occurs (searched as ASCII and as UTF-16LE).

Exit code 1 when a check fails: console subsystem, FileVersion != --expect-version, an icon size
from --ico missing in the exe, a forbidden string found, or the file is not a valid PE. Unsigned is a
warning only. Exit code 0 otherwise.
"""
from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path

MACHINES = {0x14C: "x86", 0x8664: "x64", 0xAA64: "arm64", 0x1C4: "arm"}
SUBSYSTEMS = {1: "NATIVE", 2: "GUI", 3: "CONSOLE", 5: "OS2_CONSOLE", 7: "POSIX_CONSOLE", 9: "WINDOWS_CE_GUI", 10: "EFI_APPLICATION"}
RT_ICON, RT_GROUP_ICON, RT_VERSION = 3, 14, 16
VERSION_KEYS = ["FileVersion", "ProductVersion", "ProductName", "FileDescription", "CompanyName", "LegalCopyright", "OriginalFilename"]


class PEError(Exception):
    pass


# ---------------------------------------------------------------------------------------------
# PE headers
# ---------------------------------------------------------------------------------------------
def parse_headers(data: bytes) -> dict:
    """Parse DOS/COFF/optional headers and the section table."""
    if len(data) < 64 or data[:2] != b"MZ":
        raise PEError("not a PE file (missing MZ header)")
    (pe_off,) = struct.unpack_from("<I", data, 0x3C)
    if pe_off + 24 > len(data) or data[pe_off : pe_off + 4] != b"PE\0\0":
        raise PEError("not a PE file (missing PE signature)")
    machine, nsec, _ts, _symptr, _nsym, opt_size, _chars = struct.unpack_from("<HHIIIHH", data, pe_off + 4)
    opt = pe_off + 24
    (magic,) = struct.unpack_from("<H", data, opt)
    if magic == 0x10B:
        dd_off, plus = opt + 96, False
    elif magic == 0x20B:
        dd_off, plus = opt + 112, True
    else:
        raise PEError(f"unknown optional header magic 0x{magic:x}")
    (subsystem,) = struct.unpack_from("<H", data, opt + 68)
    (ndirs,) = struct.unpack_from("<I", data, dd_off - 4)
    dirs = []
    for i in range(min(ndirs, 16)):
        rva, size = struct.unpack_from("<II", data, dd_off + 8 * i)
        dirs.append((rva, size))
    sec_off = opt + opt_size
    sections = []
    for i in range(nsec):
        name, vsize, vaddr, rawsize, rawptr = struct.unpack_from("<8sIIII", data, sec_off + 40 * i)
        sections.append({"name": name.rstrip(b"\0").decode("latin1"), "vsize": vsize, "vaddr": vaddr, "rawsize": rawsize, "rawptr": rawptr})
    return {"machine": machine, "pe32plus": plus, "subsystem": subsystem, "dirs": dirs, "sections": sections}


def rva_to_offset(sections: list, rva: int) -> int:
    for s in sections:
        span = max(s["vsize"], s["rawsize"])
        if s["vaddr"] <= rva < s["vaddr"] + span:
            return rva - s["vaddr"] + s["rawptr"]
    raise PEError(f"RVA 0x{rva:x} is not inside any section")


# ---------------------------------------------------------------------------------------------
# resources
# ---------------------------------------------------------------------------------------------
def parse_resources(data: bytes, hdr: dict) -> dict:
    """Return {type_id: {name_id_or_str: bytes}} (first language of each entry). Empty if no .rsrc."""
    if len(hdr["dirs"]) <= 2 or hdr["dirs"][2][0] == 0:
        return {}
    root = rva_to_offset(hdr["sections"], hdr["dirs"][2][0])

    def read_name(off: int):
        (n,) = struct.unpack_from("<H", data, root + off)
        return data[root + off + 2 : root + off + 2 + 2 * n].decode("utf-16le", "replace")

    def entries(dir_off: int):
        _c, _t, _maj, _min, n_named, n_id = struct.unpack_from("<IIHHHH", data, root + dir_off)
        for i in range(n_named + n_id):
            name, target = struct.unpack_from("<II", data, root + dir_off + 16 + 8 * i)
            key = read_name(name & 0x7FFFFFFF) if name & 0x80000000 else name
            yield key, target & 0x7FFFFFFF, bool(target & 0x80000000)

    out: dict = {}
    try:
        for tkey, toff, tdir in entries(0):
            if not tdir:
                continue
            for nkey, noff, ndir in entries(toff):
                leaf_off = noff
                if ndir:  # descend to the first language entry
                    langs = list(entries(noff))
                    if not langs:
                        continue
                    leaf_off = langs[0][1]
                rva, size, _cp, _r = struct.unpack_from("<IIII", data, root + leaf_off)
                start = rva_to_offset(hdr["sections"], rva)
                out.setdefault(tkey, {})[nkey] = data[start : start + size]
    except (struct.error, PEError):
        pass  # a damaged resource tree: report what we found
    return out


def parse_group_icon(blob: bytes) -> list:
    """GRPICONDIR -> [{width, height, bytes, id}] (width/height 0 mean 256)."""
    _res, _kind, count = struct.unpack_from("<HHH", blob, 0)
    entries = []
    for i in range(count):
        w, h, _cc, _r, _planes, _bits, nbytes, rid = struct.unpack_from("<BBBBHHIH", blob, 6 + 14 * i)
        entries.append({"width": w or 256, "height": h or 256, "bytes": nbytes, "id": rid})
    return entries


def embedded_icons(resources: dict) -> dict:
    """{size: [icon image bytes, ...]} merged across all RT_GROUP_ICON groups."""
    icons = resources.get(RT_ICON, {})
    found: dict = {}
    for blob in resources.get(RT_GROUP_ICON, {}).values():
        try:
            group = parse_group_icon(blob)
        except struct.error:
            continue
        for e in group:
            found.setdefault(e["width"], []).append(icons.get(e["id"], b""))
    return found


def parse_ico_file(path: Path) -> dict:
    """{size: image bytes} from an .ico file."""
    data = path.read_bytes()
    _r, kind, count = struct.unpack_from("<HHH", data, 0)
    if kind != 1:
        raise PEError(f"{path} is not an .ico file")
    out = {}
    for i in range(count):
        w, _h, _cc, _r2, _pl, _bits, nbytes, off = struct.unpack_from("<BBBBHHII", data, 6 + 16 * i)
        out[w or 256] = data[off : off + nbytes]
    return out


# ---------------------------------------------------------------------------------------------
# version info (VS_VERSIONINFO)
# ---------------------------------------------------------------------------------------------
def _block(data: bytes, off: int):
    """Header of one version block -> (length, value_length, type, key, value_start, children_start)."""
    length, vlen, typ = struct.unpack_from("<HHH", data, off)
    end = off + 6
    while end + 1 < len(data) and data[end : end + 2] != b"\0\0":
        end += 2
    key = data[off + 6 : end].decode("utf-16le", "replace")
    value_start = (end + 2 + 3) & ~3  # keys are followed by padding to a DWORD boundary (offsets are absolute but blobs start aligned)
    return length, vlen, typ, key, value_start


def parse_version_info(blob: bytes) -> dict:
    """Return {'strings': {key: value}, 'fixed_file_version': 'a.b.c.d' | None}."""
    result = {"strings": {}, "fixed_file_version": None}
    if len(blob) < 8:
        return result
    length, vlen, _typ, key, vstart = _block(blob, 0)
    length = min(length, len(blob)) or len(blob)
    if key != "VS_VERSION_INFO":
        return result
    pos = vstart
    if vlen >= 52 and struct.unpack_from("<I", blob, pos)[0] == 0xFEEF04BD:
        _sig, _sv, fv_ms, fv_ls = struct.unpack_from("<IIII", blob, pos)
        result["fixed_file_version"] = f"{fv_ms >> 16}.{fv_ms & 0xFFFF}.{fv_ls >> 16}.{fv_ls & 0xFFFF}"
    pos = (pos + vlen + 3) & ~3
    while pos + 6 <= length:  # StringFileInfo / VarFileInfo
        blen, _bvl, _bt, bkey, bstart = _block(blob, pos)
        if blen == 0:
            break
        if bkey == "StringFileInfo":
            tpos = bstart
            while tpos + 6 <= pos + blen:  # StringTable(s)
                tlen, _tv, _tt, _tkey, tstart = _block(blob, tpos)
                if tlen == 0:
                    break
                spos = tstart
                while spos + 6 <= tpos + tlen:  # String entries
                    slen, svl, _st, skey, sstart = _block(blob, spos)
                    if slen == 0:
                        break
                    raw = blob[sstart : sstart + svl * 2]
                    result["strings"][skey] = raw.decode("utf-16le", "replace").rstrip("\0")
                    spos = (spos + slen + 3) & ~3
                tpos = (tpos + tlen + 3) & ~3
        pos = (pos + blen + 3) & ~3
    return result


# ---------------------------------------------------------------------------------------------
# strings
# ---------------------------------------------------------------------------------------------
def count_forbidden(data: bytes, needle: str) -> dict:
    """Occurrences of `needle` as ASCII/UTF-8 and as UTF-16LE (case-sensitive)."""
    return {"ascii": data.count(needle.encode("utf-8")), "utf16": data.count(needle.encode("utf-16le"))}


def versions_match(found: str | None, expected: str) -> bool:
    """FileVersion is usually 'X.Y.Z' or 'X.Y.Z.0' depending on the toolchain."""
    if not found:
        return False
    return found == expected or found == expected + ".0"


# ---------------------------------------------------------------------------------------------
# the report
# ---------------------------------------------------------------------------------------------
def inspect(path: Path, ico: Path | None = None, expect_version: str | None = None, forbid: list | None = None) -> dict:
    data = path.read_bytes()
    hdr = parse_headers(data)
    res = parse_resources(data, hdr)
    ver_blobs = list(res.get(RT_VERSION, {}).values())
    ver = parse_version_info(ver_blobs[0]) if ver_blobs else {"strings": {}, "fixed_file_version": None}
    icons = embedded_icons(res)
    sec_rva, sec_size = hdr["dirs"][4] if len(hdr["dirs"]) > 4 else (0, 0)

    report = {
        "file": str(path),
        "size_bytes": len(data),
        "machine": MACHINES.get(hdr["machine"], f"0x{hdr['machine']:x}"),
        "subsystem": SUBSYSTEMS.get(hdr["subsystem"], str(hdr["subsystem"])),
        "version_info": {k: ver["strings"].get(k) for k in VERSION_KEYS},
        "fixed_file_version": ver["fixed_file_version"],
        "icon_sizes": sorted(icons),
        "signed": sec_size > 0,
        "icon_match": None,
        "forbidden": {},
        "failures": [],
        "warnings": [],
    }
    fail, warn = report["failures"], report["warnings"]

    if report["subsystem"] != "GUI":
        fail.append(f"subsystem is {report['subsystem']}, expected GUI (a console window will open next to the app; "
                    'add #![cfg_attr(all(windows, not(debug_assertions)), windows_subsystem = "windows")])')
    if not ver_blobs:
        warn.append("no version info resource")
    if expect_version is not None:
        fv = report["version_info"]["FileVersion"]
        if not (versions_match(fv, expect_version) or versions_match(report["fixed_file_version"], expect_version)):
            fail.append(f"FileVersion is {fv!r} (fixed {report['fixed_file_version']!r}), expected {expect_version}")
    if not report["icon_sizes"]:
        warn.append("no icon resources embedded (the exe will show the generic icon)")
    if ico is not None:
        want = parse_ico_file(ico)
        match = {}
        for size, image in sorted(want.items()):
            have = icons.get(size)
            if have is None:
                match[size] = "missing"
                fail.append(f"icon size {size}x{size} from {ico.name} is not embedded in the exe")
            elif image in have:
                match[size] = "identical"
            else:
                match[size] = "differs"
                warn.append(f"icon {size}x{size} is embedded but its bytes differ from {ico.name} (re-encoded or a different icon)")
        report["icon_match"] = match
    for needle in forbid or []:
        counts = count_forbidden(data, needle)
        report["forbidden"][needle] = counts
        if counts["ascii"] or counts["utf16"]:
            fail.append(f"forbidden string {needle!r} found ({counts['ascii']} ascii, {counts['utf16']} utf-16)")
    if not report["signed"]:
        warn.append("not Authenticode-signed (Windows SmartScreen will warn on first run)")
    return report


def format_report(r: dict) -> str:
    lines = [f"File:        {r['file']}", f"Size:        {r['size_bytes']:,} bytes ({r['size_bytes'] / 1048576:.1f} MiB)",
             f"Machine:     {r['machine']}", f"Subsystem:   {r['subsystem']}" + ("" if r["subsystem"] == "GUI" else "   <-- PROBLEM")]
    lines.append("Version info:")
    for k in VERSION_KEYS:
        lines.append(f"  {k + ':':17} {r['version_info'][k]!s}")
    if r["fixed_file_version"]:
        lines.append(f"  {'Fixed version:':17} {r['fixed_file_version']}")
    sizes = ", ".join(f"{s}" for s in r["icon_sizes"]) or "none"
    lines.append(f"Icon sizes:  {sizes}")
    if r["icon_match"] is not None:
        lines.append("Icon vs --ico: " + ", ".join(f"{s}={v}" for s, v in r["icon_match"].items()))
    lines.append(f"Signed:      {'yes' if r['signed'] else 'no'}")
    for needle, c in r["forbidden"].items():
        lines.append(f"Forbid {needle!r}: {c['ascii']} ascii, {c['utf16']} utf-16")
    for w in r["warnings"]:
        lines.append(f"WARNING: {w}")
    for f in r["failures"]:
        lines.append(f"FAIL: {f}")
    lines.append("RESULT: " + ("FAIL" if r["failures"] else "ok"))
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Inspect a Windows PE file (stdlib only).")
    p.add_argument("exe", type=Path)
    p.add_argument("--ico", type=Path, help="compare embedded icons with this .ico")
    p.add_argument("--expect-version", help="required FileVersion, e.g. 1.2.3")
    p.add_argument("--forbid", action="append", default=[], metavar="STRING", help="fail if this string appears (repeatable)")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    args = p.parse_args(argv)
    try:
        report = inspect(args.exe, args.ico, args.expect_version, args.forbid)
    except (PEError, OSError, struct.error) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2) if args.json else format_report(report))
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    sys.exit(main())
