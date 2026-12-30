"""Route 4 (D-1397): deterministic code-authored peak segment on the pixel grid.

Chain: kf2 -> kf2b -> kf3 (hold, trembling) -> kf3b -> kf4.
Transitions are Bayer ordered-dissolves on the 128x192 grid (strictly
on-palette: every output pixel is a keyframe pixel). Tremble is integer
grid jitter via padded crop. 48 frames @24fps, output NN-upscaled 512x768.
"""
import numpy as np
from PIL import Image
import subprocess, math, os

K = {}
for name, f in [('kf2','kf2-building'), ('kf2b','kf2b-midbuild'), ('kf3','kf3-peak'),
                ('kf3b','kf3b-softening'), ('kf4','kf4-deeptrance')]:
    K[name] = np.asarray(Image.open(f'keyframes/{f}-grid.png').convert('RGB'), dtype=np.uint8)
H, W, _ = K['kf2'].shape  # 192,128,3
BG = K['kf2'][0,0].copy()

BAYER = np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],
                  [12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],
                  [3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],
                  [15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]], dtype=np.float64)/64.0
THR = np.tile(BAYER, (H//8+1, W//8+1))[:H, :W]

def dissolve(a, b, p):
    """p in [0,1] eased progress; pixel takes b where threshold < p."""
    if p <= 0: return a.copy()
    if p >= 1: return b.copy()
    mask = THR < p
    return np.where(mask[..., None], b, a)

def jitter(img, dx, dy):
    pad = np.zeros((H+4, W+4, 3), dtype=np.uint8); pad[:] = BG
    pad[2:2+H, 2:2+W] = img
    return pad[2+dy:2+dy+H, 2+dx:2+dx+W].copy()

def ease(p): return p*p*(3-2*p)

frames = []
def add(img): frames.append(img)

# 0-7: kf2 -> kf2b, jitter ramps in
for i in range(8):
    p = ease((i+1)/8)
    amp = 1 if i >= 5 else 0
    dx = amp * (1 if i % 2 == 0 else -1)
    add(jitter(dissolve(K['kf2'], K['kf2b'], p), dx, 0))
# 8-15: kf2b -> kf3, jitter +-1
for i in range(8):
    p = ease((i+1)/8)
    dx = 1 if i % 2 == 0 else -1
    dy = 1 if i in (3, 4) else 0
    add(jitter(dissolve(K['kf2b'], K['kf3'], p), dx, dy))
# 16-31: kf3 trembling hold: sinusoidal jitter + breath sink + 2 shudders
for i in range(16):
    t = i/16.0
    dx = int(round(1.4*math.sin(2*math.pi*3.0*t)))
    dy = int(round(1.2*math.sin(2*math.pi*4.0*t + 1.0))) + (1 if 0.25 < t < 0.6 else 0)
    if i in (5, 11):  # shudder jolts
        dx, dy = 2, -1
    add(jitter(K['kf3'], dx, dy))
# 32-39: kf3 -> kf3b, jitter decays
for i in range(8):
    p = ease((i+1)/8)
    dx = (1 if i % 2 == 0 else -1) if i < 5 else 0
    add(jitter(dissolve(K['kf3'], K['kf3b'], p), dx, 0))
# 40-47: kf3b -> kf4, settles; final frame is exactly kf4
for i in range(8):
    p = ease((i+1)/8)
    add(dissolve(K['kf3b'], K['kf4'], p))
assert len(frames) == 48, len(frames)

os.makedirs('work/peakcode-frames', exist_ok=True)
for i, f in enumerate(frames):
    Image.fromarray(f, 'RGB').resize((512, 768), Image.NEAREST).save(f'work/peakcode-frames/f{i:02d}.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','24','-i','work/peakcode-frames/f%02d.png',
                '-c:v','libx264','-pix_fmt','yuv420p','-crf','10','work/peak-code.tmp.mp4'], check=True)
print('peak-code.tmp.mp4 written, 48 frames')
