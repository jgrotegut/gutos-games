"""Nexus sky for the GUTOS Games header: Rift Rogue's title-screen void (its colour ramp, pooled light and low mist),
without the island or light shafts. 640 x 120, shown at 3x; tiles sideways. (c) 2026 GUTOS LLC
  python3 images/make_games_sky.py"""
import os
import numpy as np
from PIL import Image
W, H = 640, 120
RAMP = ["07060f", "0d0b1c", "141128", "1c1836", "26214a", "332c5e", "463d78", "5e5494"]
rgb = lambda h: [int(h[i:i + 2], 16) for i in (0, 2, 4)]
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + .5) / 16
y, x = np.mgrid[0:H, 0:W].astype(float)
wave = lambda terms: sum(a * np.sin(2 * np.pi * (k * x / W + p)) for a, k, p in terms)      # whole cycles, so it tiles
v = 1.0 + 2.1 * np.exp(-((x - W / 2) / 120) ** 2 - ((y - 52) / 40) ** 2)                     # light pooled behind the mark
for base, depth, amp, terms in ((96, 46, 1.9, [(.5, 2, .1), (.3, 5, .4), (.2, 9, .7)]),     # two banks of mist
                                (112, 26, 1.5, [(.5, 3, .6), (.3, 7, .5), (.2, 11, .1)])):
    v += amp * np.clip((y - base - 9 * wave(terms)) / depth + .5, 0, 1)
lo = np.floor(v).astype(int)
idx = np.clip(lo + ((v - lo) > np.tile(BAYER, (H // 4, W // 4))), 0, len(RAMP) - 1)
img = np.array([rgb(c) for c in RAMP], np.uint8)[idx]
rng = np.random.default_rng(11)
for i in range(64):
    sx, sy = int(rng.integers(2, W - 2)), int(rng.integers(3, H - 12))
    if 205 < sx < 435 and 20 < sy < 92:                                                     # keep the mark and tagline clear
        continue
    col = rgb(["f1e6ff", "cbbfe6", "8a80b0", "8a80b0"][int(rng.integers(0, 4))])
    img[sy, sx] = col
    if i % 13 == 0:                                                                         # a few twinkle as small crosses
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            img[sy + dy, sx + dx] = rgb("8a80b0")
Image.fromarray(img).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "games-sky.png"), optimize=True)
