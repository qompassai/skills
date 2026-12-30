"""Variant harness for the stronger-cross pass (v4): parameterised copy of
cure_eyes.py's geometry so pc / core size / profile can be swept without
editing the script of record. Paints from the PRE-CURE (v2) keyframes so
each variant is a clean single application, same as v3 was.
"""
import math, sys
import numpy as np
from PIL import Image

WHITE = (251, 251, 252)
GRAY = (223, 223, 227)
PUPIL = (62, 58, 93)
IRIS = (116, 74, 161)
IRIS_LT = (134, 87, 166)
IRIS_PALE = (155, 112, 177)
S_SHADOW = (196, 130, 149)
MASK_BASE = {WHITE, GRAY, IRIS, IRIS_LT, IRIS_PALE}
GAPSET = {(181, 152, 205), (182, 151, 205), (185, 156, 207), S_SHADOW}

def make_eyes(pc_l, pc_r, core_half, core_rows, base, peak, width, core_full):
    return [
        dict(x0=48, x1=64, y0=54, y1=60, pc=pc_l, extra=set(), sliver_top=59,
             core_half=core_half, core_rows=core_rows, base=base, peak=peak,
             width=width, core_full=core_full),
        dict(x0=80, x1=90, y0=62, y1=72, pc=pc_r, extra={S_SHADOW}, sliver_top=99,
             core_half=core_half, core_rows=core_rows, base=base, peak=peak,
             width=width, core_full=core_full),
    ]

def cap_depth(x, eye, h):
    prof = eye['base'] + eye['peak'] * math.exp(-((x - eye['pc']) / eye['width']) ** 2)
    d = int(round(h * prof))
    return max(1, min(d, h - 1)) if h >= 2 else 1

def cure(img, eyes):
    out = img.copy()
    for eye in eyes:
        maskset = MASK_BASE | eye['extra']
        for x in range(eye['x0'], eye['x1'] + 1):
            rows = [y for y in range(eye['y0'], eye['y1'] + 1)
                    if tuple(img[y, x]) in maskset]
            if not rows:
                continue
            t, b = min(rows), max(rows)
            rows = sorted(set(rows) | {y for y in range(t, b + 1)
                                       if tuple(img[y, x]) in GAPSET})
            h = len(rows)
            if t >= eye['sliver_top']:
                for y in rows:
                    out[y, x] = WHITE
                continue
            d = cap_depth(x, eye, h)
            core = abs(x - eye['pc']) <= eye['core_half']
            core_inner = abs(x - eye['pc']) <= 1
            for i, y in enumerate(rows):
                if i < d:
                    if core and (i < eye['core_rows'] or (eye['core_full'] and core_inner)):
                        out[y, x] = PUPIL
                    elif i == d - 1 and d >= 2:
                        out[y, x] = IRIS_LT
                    else:
                        out[y, x] = IRIS
                elif i == h - 1 and h - d >= 2:
                    out[y, x] = GRAY
                else:
                    out[y, x] = WHITE
    return out

VARIANTS = {
    # name: (pc_l, pc_r, core_half, core_rows, base, peak, width, core_full)
    'v3':  (59, 82, 1, 2, 0.30, 0.45, 4.5, False),
    's1':  (60, 81, 2, 3, 0.30, 0.50, 4.0, False),
    's2':  (61, 80, 2, 3, 0.28, 0.55, 3.8, True),
    's3':  (62, 79, 2, 4, 0.26, 0.60, 3.5, True),
    's4':  (61, 80, 2, 3, 0.12, 0.75, 3.2, True),
    's5':  (62, 79, 2, 4, 0.05, 0.85, 2.8, True),
}

def run(name, src, dst):
    eyes = make_eyes(*VARIANTS[name])
    img = np.asarray(Image.open(src).convert('RGB'), dtype=np.uint8)
    before = set(map(tuple, img.reshape(-1, 3)))
    out = cure(img, eyes)
    after = set(map(tuple, out.reshape(-1, 3)))
    assert after <= before, f"{name}: new colours {after - before}"
    Image.fromarray(out, 'RGB').save(dst)
    print(f"{name} -> {dst} (palette preserved)")

if __name__ == '__main__':
    name, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    run(name, src, dst)
