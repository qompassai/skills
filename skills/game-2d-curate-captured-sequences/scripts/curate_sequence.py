#!/usr/bin/env python3
"""Curate a captured frame sequence into an animation set.

The project's captured-sequence curation stage (skill
game-2d-curate-captured-sequences; design: hatch
~/workspace/spriteship-candidates-20261227/C1-DESIGN.md).

Reads a frozen captured-curation/1 spec and a source (a directory of
frames listed explicitly in the spec, or a tileset plus a playback
list), thins the sequence without dropping named keyframes, measures
the LOOP-CLOSURE gate on the thinned endpoints, and emits the
selected frames plus curation-manifest.json.

No frame is ever resampled or altered. An intended loop that fails
the closure gate is refused: the manifest is written with verdict
FAIL and no frames are emitted.

Exit codes: 0 = curated (gate PASS or not-applicable);
2 = refused (failure class named on stderr and in the manifest).
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

DEFAULT_CLOSURE_BAR = 0.05


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def frame_sha256(img: Image.Image) -> str:
    """Hash of the frame's pixel content (mode + size + raw pixels)."""
    rgba = img.convert("RGBA")
    return sha256_bytes(rgba.mode.encode() + str(rgba.size).encode() + rgba.tobytes())


def colour_set_digest(images) -> tuple[str, int]:
    colours = set()
    for img in images:
        colours.update(img.convert("RGBA").getdata())
    digest = sha256_bytes(canonical_json(sorted(colours)))
    return digest, len(colours)


def closure_metrics(first: Image.Image, last: Image.Image) -> dict:
    """LOOP-CLOSURE metric between the loop's endpoint frames.

    closure_error = 0.5 * mask_diff + 0.5 * colour_diff, in [0, 1].
    Identical frames read exactly 0.0.
    """
    a = first.convert("RGBA")
    b = last.convert("RGBA")
    pa = list(a.getdata())
    pb = list(b.getdata())
    union = 0
    mask_diff_px = 0
    colour_sum = 0.0
    for (r1, g1, b1, al1), (r2, g2, b2, al2) in zip(pa, pb):
        o1 = al1 > 0
        o2 = al2 > 0
        if o1 != o2:
            mask_diff_px += 1
        if o1 or o2:
            union += 1
            colour_sum += (abs(r1 - r2) + abs(g1 - g2) + abs(b1 - b2)) / (3 * 255)
    if union == 0:
        mask_diff = 0.0
        colour_diff = 0.0
    else:
        mask_diff = mask_diff_px / union
        colour_diff = colour_sum / union
    return {
        "mask_diff": round(mask_diff, 6),
        "colour_diff": round(colour_diff, 6),
        "closure_error": round(0.5 * mask_diff + 0.5 * colour_diff, 6),
    }


def select_indices(source_len: int, keyframes: list[int], target_count) -> list[int]:
    """Thinning selection: endpoints + keyframes, filled by
    largest-gap bisection. Pure function of its arguments."""
    mandatory = sorted({0, source_len - 1} | set(keyframes))
    if target_count is None or target_count >= source_len:
        return list(range(source_len))
    if target_count < len(mandatory):
        raise Refusal(
            "CC-2",
            f"target_count {target_count} is below the mandatory set "
            f"(endpoints + keyframes = {mandatory}); a thin that drops "
            f"a named keyframe is a different animation",
        )
    selected = list(mandatory)
    while len(selected) < target_count:
        s = sorted(selected)
        best_gap = None
        best_mid = None
        for lo, hi in zip(s, s[1:]):
            gap = hi - lo
            if gap <= 1:
                continue
            mid = (lo + hi) // 2
            if best_gap is None or gap > best_gap:
                best_gap = gap
                best_mid = mid
        if best_mid is None:  # nothing left to add
            break
        selected.append(best_mid)
    return sorted(selected)


class Refusal(Exception):
    def __init__(self, failure_class: str, message: str):
        super().__init__(message)
        self.failure_class = failure_class
        self.message = message


def load_frames(spec: dict, source_dir: Path):
    """Expand the spec's source into an ordered list of RGBA images.

    Returns (images, source_indices, source_block): source_indices[i]
    is the index the manifest reports for expanded frame i — the
    frame's position for a sequence, the tile index for a tileset
    (a repeated tile reports the same index at each appearance).
    Raises Refusal (CC-1/CC-3/CC-5) on contract breaches.
    """
    cell_w = spec["cell"]["width"]
    cell_h = spec["cell"]["height"]
    kind = spec["source"]["kind"]

    if kind == "frame-sequence":
        names = spec["source"].get("frames")
        if not names:
            raise Refusal(
                "CC-5",
                "sequence source declares no explicit ordered frames "
                "list; capture order is declared, never inferred",
            )
        images = []
        hashes = []
        for name in names:
            path = source_dir / name
            if not path.is_file():
                raise Refusal("CC-5", f"declared frame {name} not found in source dir")
            raw = path.read_bytes()
            hashes.append({"file": name, "sha256": sha256_bytes(raw)})
            img = Image.open(path).convert("RGBA")
            if img.size != (cell_w, cell_h):
                raise Refusal(
                    "CC-1",
                    f"frame {name} is {img.size[0]}x{img.size[1]}, "
                    f"cell is {cell_w}x{cell_h}; frames are never resampled to fit",
                )
            images.append(img)
        return images, list(range(len(images))), {"kind": kind, "frames": hashes}

    if kind == "tileset":
        ts = spec["source"]["tileset"]
        path = source_dir / ts["file"]
        if not path.is_file():
            raise Refusal("CC-5", f"tileset {ts['file']} not found in source dir")
        sheet = Image.open(path).convert("RGBA")
        if sheet.size[0] % cell_w or sheet.size[1] % cell_h:
            raise Refusal(
                "CC-1",
                f"tileset {ts['file']} is {sheet.size[0]}x{sheet.size[1]}, "
                f"not an exact multiple of cell {cell_w}x{cell_h}",
            )
        cols = sheet.size[0] // cell_w
        rows = sheet.size[1] // cell_h
        tile_count = cols * rows
        playback = ts["playback"]
        images = []
        for pos, idx in enumerate(playback):
            if idx < 0 or idx >= tile_count:
                raise Refusal(
                    "CC-3",
                    f"playback position {pos} names tile {idx}, "
                    f"tileset holds {tile_count} tiles",
                )
            x = (idx % cols) * cell_w
            y = (idx // cols) * cell_h
            images.append(sheet.crop((x, y, x + cell_w, y + cell_h)))
        return images, list(playback), {
            "kind": kind,
            "file": ts["file"],
            "sha256": sha256_bytes(path.read_bytes()),
            "tile_count": tile_count,
            "playback": playback,
        }

    raise Refusal("CC-5", f"unknown source kind {kind!r}")


def curate(spec: dict, source_dir: Path, out_dir: Path) -> dict:
    spec_sha = sha256_bytes(canonical_json(spec))
    images, source_indices, source_block = load_frames(spec, source_dir)
    source_len = len(images)

    keyframes = spec.get("keyframes", [])
    for k in keyframes:
        if k < 0 or k >= source_len:
            raise Refusal(
                "CC-3",
                f"keyframe {k} names no source frame (source holds {source_len})",
            )

    selected = select_indices(source_len, keyframes, spec.get("target_count"))
    out_images = [images[i] for i in selected]

    loop = spec.get("loop", {})
    intended = bool(loop.get("intended", False))
    bar = loop.get("closure_bar", DEFAULT_CLOSURE_BAR)
    metrics = closure_metrics(out_images[0], out_images[-1])
    if not intended:
        verdict = "not-applicable"
    elif metrics["closure_error"] <= bar:
        verdict = "PASS"
    else:
        verdict = "FAIL"

    in_digest, _ = colour_set_digest(images)
    out_digest, _ = colour_set_digest(out_images)
    in_colours = set()
    for img in images:
        in_colours.update(img.convert("RGBA").getdata())
    out_colours = set()
    for img in out_images:
        out_colours.update(img.convert("RGBA").getdata())

    manifest = {
        "schema": "curation-manifest/1",
        "spec_id": spec["spec_id"],
        "spec_sha256": spec_sha,
        "consumer": spec.get("consumer"),
        "artefact_class": spec.get("artefact_class"),
        "cell": spec["cell"],
        "source": source_block,
        "source_frame_count": source_len,
        "keyframes": sorted(keyframes),
        "target_count": spec.get("target_count"),
        "selection": [
            {
                "output_index": out_idx,
                "source_index": source_indices[src_pos],
                "source_position": src_pos,
                "keyframe": src_pos in set(keyframes),
                "endpoint": src_pos in (0, source_len - 1),
                "sha256": frame_sha256(images[src_pos]),
            }
            for out_idx, src_pos in enumerate(selected)
        ],
        "loop_closure": {
            "intended": intended,
            "bar": bar,
            "first_output_index": 0,
            "last_output_index": len(selected) - 1,
            "first_sha256": frame_sha256(out_images[0]),
            "last_sha256": frame_sha256(out_images[-1]),
            **metrics,
            "verdict": verdict,
        },
        "sub_anims": spec.get("sub_anims", []),
        "colour_set_digest_inputs": in_digest,
        "colour_set_digest_outputs": out_digest,
        "colours_dropped_by_thinning": len(in_colours - out_colours),
    }

    for sub in manifest["sub_anims"]:
        if sub["start"] < 0 or sub["end"] >= len(selected) or sub["start"] > sub["end"]:
            raise Refusal(
                "CC-3",
                f"sub-anim {sub.get('name')!r} range {sub['start']}..{sub['end']} "
                f"is outside the {len(selected)} output frames",
            )

    out_dir.mkdir(parents=True, exist_ok=True)
    if verdict == "FAIL":
        manifest["refusal"] = {
            "failure_class": "CC-4",
            "message": (
                f"loop-closure gate: closure_error {metrics['closure_error']} "
                f"exceeds the spec bar {bar} on an intended loop; "
                f"curated frames withheld"
            ),
        }
        (out_dir / "curation-manifest.json").write_bytes(canonical_json(manifest) + b"\n")
        raise Refusal("CC-4", manifest["refusal"]["message"])

    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)
    for out_idx, img in enumerate(out_images):
        img.save(frames_dir / f"frame-{out_idx:04d}.png")
    (out_dir / "curation-manifest.json").write_bytes(canonical_json(manifest) + b"\n")
    return manifest


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--spec", required=True, help="captured-curation/1 spec JSON")
    ap.add_argument("--source-dir", required=True, help="directory holding the source frames/tileset")
    ap.add_argument("--out", required=True, help="output directory")
    args = ap.parse_args(argv)

    spec_path = Path(args.spec)
    spec = json.loads(spec_path.read_text())
    if spec.get("schema") != "captured-curation/1":
        print(f"refused: spec schema is {spec.get('schema')!r}, want 'captured-curation/1'", file=sys.stderr)
        return 2
    try:
        manifest = curate(spec, Path(args.source_dir), Path(args.out))
    except Refusal as r:
        print(f"curation refused [{r.failure_class}]: {r.message}", file=sys.stderr)
        return 2
    lc = manifest["loop_closure"]
    print(
        f"curated {len(manifest['selection'])} of {manifest['source_frame_count']} frames; "
        f"loop-closure {lc['verdict']} (error {lc['closure_error']}, bar {lc['bar']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
