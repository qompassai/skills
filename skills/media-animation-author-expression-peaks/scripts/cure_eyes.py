"""Eye cure (user verdict 2026-12-22 18:50 PT): kf3/kf3b pupils read DOWN.
Repaint both eye interiors on the 128x192 grid, palette colours only:
iris/pupil mass anchored to the TOP of the opening and displaced toward
the nose (cross-eyed) -- cap depth is deepest at the pupil centre on the
inner side and ramps down toward the outer corner, so the band visibly
slopes toward the nose; pupil core (darkest palette colour) sits at the
top-inner; white sclera below. Column-wise over the existing eye-interior
mask (plus small gap fills bracketed by eye pixels), so the eye outline
and lash lines are untouched.

v4 strengthening (user ruling 2026-12-22 19:00 PT, "run the cross
stronger"): profile centres pushed further toward the nose (left pc
59->61, right pc 82->80, so the cores sit 19 px apart instead of 23),
profile steepened (base 0.30->0.12, peak 0.45->0.75, width 4.5->3.2) so
the iris mass wedges at the inner-top and the outer opening opens into
white, and the pupil core widened (|x-pc|<=2, top 3 rows, full band
depth at |x-pc|<=1). Selected as variant s4 from a five-variant sweep
(work/cure_eyes_variants.py, sheets in work/v4check/): s1-s3 barely
moved the read; s5 thinned the outer band past presence.

Usage: cure_eyes.py <src.png> <dst.png>
"""
import sys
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

# eye: bbox, pupil centre x (displaced toward the nose from eye centre:
# left eye centre ~55 -> pc 61; right eye centre ~85 -> pc 80), sliver_top
EYES = [
    dict(x0=48, x1=64, y0=54, y1=60, pc=61, extra=set(), sliver_top=59),
    dict(x0=80, x1=90, y0=62, y1=72, pc=80, extra={S_SHADOW}, sliver_top=99),
]

def cap_depth(x, eye, h):
    """Iris band depth at column x: fullest at the (inward-displaced)
    pupil centre, easing off toward both corners -- the band reads as
    the top slice of an iris whose pupil sits up and toward the nose."""
    import math
    prof = 0.12 + 0.75 * math.exp(-((x - eye['pc']) / 3.2) ** 2)
    d = int(round(h * prof))
    return max(1, min(d, h - 1)) if h >= 2 else 1

def cure(img):
    out = img.copy()
    for eye in EYES:
        maskset = MASK_BASE | eye['extra']
        for x in range(eye['x0'], eye['x1'] + 1):
            rows = [y for y in range(eye['y0'], eye['y1'] + 1)
                    if tuple(img[y, x]) in maskset]
            if not rows:
                continue
            t, b = min(rows), max(rows)
            # fill small bracketed gaps (stray hair/shadow pixels inside
            # the opening) so the band paints solid
            rows = sorted(set(rows) | {y for y in range(t, b + 1)
                                       if tuple(img[y, x]) in GAPSET})
            h = len(rows)
            if t >= eye['sliver_top']:
                for y in rows:
                    out[y, x] = WHITE
                continue
            d = cap_depth(x, eye, h)
            core = abs(x - eye['pc']) <= 2
            core_inner = abs(x - eye['pc']) <= 1
            for i, y in enumerate(rows):
                if i < d:
                    if core and (core_inner or i <= 2):
                        out[y, x] = PUPIL          # pupil core, top-inner
                    elif i == d - 1 and d >= 2:
                        out[y, x] = IRIS_LT        # iris lower edge
                    else:
                        out[y, x] = IRIS
                elif i == h - 1 and h - d >= 2:
                    out[y, x] = GRAY               # lower-lid shade
                else:
                    out[y, x] = WHITE
    return out

def main():
    src, dst = sys.argv[1], sys.argv[2]
    img = np.asarray(Image.open(src).convert('RGB'), dtype=np.uint8)
    before = set(map(tuple, img.reshape(-1, 3)))
    out = cure(img)
    after = set(map(tuple, out.reshape(-1, 3)))
    assert after <= before, f"new colours introduced: {after - before}"
    Image.fromarray(out, 'RGB').save(dst)
    print(f"{dst}: palette preserved ({len(after)} colours)")

if __name__ == '__main__':
    main()
