#!/usr/bin/env python3
"""Gate tests for curate_sequence.py (skill game-2d-curate-captured-sequences).

Planted fixtures, per the C1 design gate:
1. a planted non-looping sequence FAILS the loop-closure gate;
2. a planted looping sequence passes at error exactly 0.0;
3. thinning preserves named keyframes and the closure reading;
4. tiles-as-frames authoring (playback list, repeats allowed);
5. twin-run manifests are byte-identical;
6. CC-1 / CC-2 / CC-3 refusals fire by name.

Run: python3 -m unittest discover -s tests -v   (from the skill dir)
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

SKILL_DIR = Path(__file__).resolve().parent.parent
TOOL = SKILL_DIR / "scripts" / "curate_sequence.py"
CELL = 16


def dot_frame(x, cell=CELL):
    """Transparent frame with a 4x4 red dot whose left edge is at x."""
    img = Image.new("RGBA", (cell, cell), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([x, 6, x + 3, 9], fill=(255, 0, 0, 255))
    return img


def write_frames(dirpath, frames):
    names = []
    for i, img in enumerate(frames):
        name = f"cap-{i:03d}.png"
        img.save(Path(dirpath) / name)
        names.append(name)
    return names


def base_spec(names, **overrides):
    spec = {
        "schema": "captured-curation/1",
        "spec_id": "test-curation",
        "consumer": "test harness",
        "artefact_class": "fixture",
        "cell": {"width": CELL, "height": CELL},
        "source": {"kind": "frame-sequence", "frames": names},
        "keyframes": [],
        "target_count": None,
        "loop": {"intended": True, "closure_bar": 0.05},
    }
    spec.update(overrides)
    return spec


def run_tool(spec, source_dir, out_dir):
    spec_path = Path(source_dir) / "spec.json"
    spec_path.write_text(json.dumps(spec))
    proc = subprocess.run(
        [sys.executable, str(TOOL), "--spec", str(spec_path),
         "--source-dir", str(source_dir), "--out", str(out_dir)],
        capture_output=True, text=True,
    )
    manifest = None
    mpath = Path(out_dir) / "curation-manifest.json"
    if mpath.is_file():
        manifest = json.loads(mpath.read_text())
    return proc, manifest


class LoopClosureGate(unittest.TestCase):
    def test_planted_non_looping_sequence_fails(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            # Dot marches right and never returns: endpoints far apart.
            frames = [dot_frame(x) for x in (0, 3, 6, 9, 12)]
            names = write_frames(src, frames)
            proc, manifest = run_tool(base_spec(names), src, Path(td) / "out")
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            self.assertIn("CC-4", proc.stderr)
            self.assertEqual(manifest["loop_closure"]["verdict"], "FAIL")
            self.assertGreater(manifest["loop_closure"]["closure_error"], 0.05)
            self.assertFalse((Path(td) / "out" / "frames").exists(),
                             "a failed gate must withhold the curated frames")

    def test_planted_looping_sequence_passes_at_zero(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            # Pendulum: last frame identical to first.
            frames = [dot_frame(x) for x in (4, 6, 8, 6, 4)]
            names = write_frames(src, frames)
            proc, manifest = run_tool(base_spec(names), src, Path(td) / "out")
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            lc = manifest["loop_closure"]
            self.assertEqual(lc["verdict"], "PASS")
            self.assertEqual(lc["closure_error"], 0.0)
            self.assertEqual(len(list((Path(td) / "out" / "frames").glob("*.png"))), 5)

    def test_unintended_loop_is_measured_not_gated(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            frames = [dot_frame(x) for x in (0, 3, 6, 9, 12)]
            names = write_frames(src, frames)
            spec = base_spec(names, loop={"intended": False, "closure_bar": 0.05})
            proc, manifest = run_tool(spec, src, Path(td) / "out")
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertEqual(manifest["loop_closure"]["verdict"], "not-applicable")
            self.assertGreater(manifest["loop_closure"]["closure_error"], 0.05)


class Thinning(unittest.TestCase):
    def test_thinning_preserves_keyframes_and_closure(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            # 16 frames; dot swings out and back so endpoints match.
            xs = [0, 1, 2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3, 2, 1, 0]
            frames = [dot_frame(x) for x in xs]
            names = write_frames(src, frames)
            spec = base_spec(names, keyframes=[3, 11], target_count=6)
            proc, manifest = run_tool(spec, src, Path(td) / "out")
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            selected = [s["source_index"] for s in manifest["selection"]]
            self.assertEqual(len(selected), 6)
            for must in (0, 3, 11, 15):
                self.assertIn(must, selected)
            flagged = {s["source_index"] for s in manifest["selection"] if s["keyframe"]}
            self.assertEqual(flagged, {3, 11})
            # Closure is read on the thinned endpoints (0 and 15: identical).
            self.assertEqual(manifest["loop_closure"]["closure_error"], 0.0)
            self.assertEqual(manifest["loop_closure"]["verdict"], "PASS")


class TilesAsFrames(unittest.TestCase):
    def test_playback_list_with_repeats(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            sheet = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
            colours = [(255, 0, 0, 255), (0, 255, 0, 255),
                       (0, 0, 255, 255), (255, 255, 0, 255)]
            for i, c in enumerate(colours):
                tile = Image.new("RGBA", (16, 16), c)
                sheet.paste(tile, ((i % 2) * 16, (i // 2) * 16))
            sheet.save(src / "tiles.png")
            spec = {
                "schema": "captured-curation/1",
                "spec_id": "test-tiles",
                "consumer": "test harness",
                "artefact_class": "fixture",
                "cell": {"width": 16, "height": 16},
                "source": {"kind": "tileset",
                           "tileset": {"file": "tiles.png",
                                       "playback": [0, 1, 2, 1, 0]}},
                "keyframes": [],
                "target_count": None,
                "loop": {"intended": True, "closure_bar": 0.05},
            }
            proc, manifest = run_tool(spec, src, Path(td) / "out")
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            sel = manifest["selection"]
            self.assertEqual([s["source_index"] for s in sel], [0, 1, 2, 1, 0])
            # The repeat (positions 1 and 3) is the same tile, hash-equal.
            self.assertEqual(sel[1]["sha256"], sel[3]["sha256"])
            self.assertNotEqual(sel[0]["sha256"], sel[1]["sha256"])
            self.assertEqual(manifest["loop_closure"]["verdict"], "PASS")
            self.assertEqual(len(list((Path(td) / "out" / "frames").glob("*.png"))), 5)


class DeterminismAndRefusals(unittest.TestCase):
    def _looping_setup(self, td):
        src = Path(td) / "src"; src.mkdir()
        frames = [dot_frame(x) for x in (4, 6, 8, 6, 4)]
        return src, write_frames(src, frames)

    def test_twin_run_manifests_byte_identical(self):
        with tempfile.TemporaryDirectory() as td:
            src, names = self._looping_setup(td)
            spec = base_spec(names)
            p1, _ = run_tool(spec, src, Path(td) / "out1")
            p2, _ = run_tool(spec, src, Path(td) / "out2")
            self.assertEqual(p1.returncode, 0)
            self.assertEqual(p2.returncode, 0)
            b1 = (Path(td) / "out1" / "curation-manifest.json").read_bytes()
            b2 = (Path(td) / "out2" / "curation-manifest.json").read_bytes()
            self.assertEqual(b1, b2)

    def test_cc1_size_drift_refused(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "src"; src.mkdir()
            frames = [dot_frame(4), Image.new("RGBA", (8, 8), (0, 0, 0, 0)), dot_frame(4)]
            names = write_frames(src, frames)
            proc, _ = run_tool(base_spec(names), src, Path(td) / "out")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("CC-1", proc.stderr)

    def test_cc2_impossible_thin_refused(self):
        with tempfile.TemporaryDirectory() as td:
            src, names = self._looping_setup(td)
            spec = base_spec(names, keyframes=[1, 2, 3], target_count=3)
            proc, _ = run_tool(spec, src, Path(td) / "out")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("CC-2", proc.stderr)

    def test_cc3_keyframe_out_of_range_refused(self):
        with tempfile.TemporaryDirectory() as td:
            src, names = self._looping_setup(td)
            spec = base_spec(names, keyframes=[99])
            proc, _ = run_tool(spec, src, Path(td) / "out")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("CC-3", proc.stderr)


if __name__ == "__main__":
    unittest.main()
