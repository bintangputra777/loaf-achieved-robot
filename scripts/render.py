"""Draw 'Loaf Achieved': a flour-dusted kitchen robot hoisting a lopsided sourdough.

Original code-drawn illustration (PIL), rendered at 2x and downscaled
to a 1024x1024 PNG at assets/entry.png. Deterministic: fixed seed.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S
rng = random.Random(20261214)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


img = Image.new("RGB", (W, H), (255, 226, 178))
d = ImageDraw.Draw(img, "RGBA")

# ---- warm kitchen wall: vertical gradient + soft window glow ----
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=lerp((255, 233, 196), (246, 183, 128), t))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([W * 0.52, -H * 0.25, W * 1.25, H * 0.55], fill=(255, 248, 205, 150))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(90 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# window, top right
wx0, wy0, wx1, wy1 = int(W * .70), int(H * .045), int(W * .95), int(H * .34)
d.rounded_rectangle([wx0, wy0, wx1, wy1], 26 * S, fill=(255, 250, 222), outline=(176, 116, 72), width=10 * S)
d.line([(wx0 + wx1) // 2, wy0, (wx0 + wx1) // 2, wy1], fill=(176, 116, 72), width=8 * S)
d.line([wx0, (wy0 + wy1) // 2, wx1, (wy0 + wy1) // 2], fill=(176, 116, 72), width=8 * S)
d.ellipse([wx0 + 30 * S, wy0 + 24 * S, wx0 + 96 * S, wy0 + 90 * S], fill=(255, 214, 92))  # sun
for cx, cy, r in [(0.82, 0.13, 34), (0.88, 0.11, 26), (0.76, 0.24, 24)]:
    d.ellipse([W * cx - r * S, H * cy - r * .55 * S, W * cx + r * S, H * cy + r * .55 * S], fill=(255, 255, 255, 220))

# shelf with jars, top left
sy = int(H * .30)
d.rounded_rectangle([int(W * .04), sy, int(W * .34), sy + 16 * S], 8 * S, fill=(166, 104, 62))
jar_cols = [(214, 92, 74), (242, 183, 84), (122, 178, 140), (240, 234, 214)]
for i, col in enumerate(jar_cols):
    jx = int(W * (.055 + i * .072))
    jh = int(H * (.085 + (i % 2) * .025))
    d.rounded_rectangle([jx, sy - jh, jx + int(W * .055), sy], 12 * S, fill=col, outline=(120, 76, 44), width=4 * S)
    d.rectangle([jx + 6 * S, sy - jh - 12 * S, jx + int(W * .055) - 6 * S, sy - jh], fill=(120, 76, 44))
    d.ellipse([jx + 10 * S, sy - jh + 14 * S, jx + 30 * S, sy - jh + 44 * S], fill=(255, 255, 255, 90))

# bunting across the top
cols = [(231, 111, 81), (244, 190, 96), (122, 178, 140), (96, 165, 196), (240, 234, 214)]
for i in range(11):
    x0 = W * (0.02 + i * 0.092)
    sag = math.sin(i / 10 * math.pi) * 34 * S
    d.polygon([(x0, 26 * S + sag), (x0 + 74 * S, 26 * S + sag + 6 * S),
               (x0 + 37 * S, 96 * S + sag)], fill=cols[i % len(cols)])
d.arc([-W * .05, -H * .16, W * 1.05, H * .16], 15, 165, fill=(150, 96, 58), width=5 * S)

# hanging pans, left
for px, pr in [(0.10, 52), (0.20, 40)]:
    cx, cy = W * px, H * .47
    d.line([cx, H * .36, cx, cy - pr * S], fill=(110, 72, 44), width=6 * S)
    d.ellipse([cx - pr * S, cy - pr * S, cx + pr * S, cy + pr * S], fill=(88, 96, 108), outline=(52, 58, 68), width=6 * S)
    d.ellipse([cx - pr * .62 * S, cy - pr * .62 * S, cx + pr * .62 * S, cy + pr * .62 * S], fill=(128, 138, 152))
    d.ellipse([cx - pr * .5 * S, cy - pr * .55 * S, cx - pr * .1 * S, cy - pr * .15 * S], fill=(255, 255, 255, 70))

# counter
cy0 = int(H * .845)
d.rectangle([0, cy0, W, H], fill=(171, 108, 66))
d.rectangle([0, cy0, W, cy0 + 14 * S], fill=(205, 144, 92))
for i in range(9):  # wood grain
    gy = cy0 + (30 + i * 16) * S
    d.line([(0, gy), (W, gy + rng.randint(-6, 6) * S)], fill=(150, 92, 54, 120), width=3 * S)

# flour sack tipped over, bottom left (the lost fight)
sx, sy2 = W * .135, H * .855
d.polygon([(sx - 95 * S, sy2 + 95 * S), (sx - 70 * S, sy2 - 55 * S), (sx + 55 * S, sy2 - 80 * S),
           (sx + 105 * S, sy2 + 60 * S), (sx + 60 * S, sy2 + 100 * S)], fill=(238, 226, 198), outline=(176, 150, 110))
d.polygon([(sx - 70 * S, sy2 - 55 * S), (sx + 55 * S, sy2 - 80 * S), (sx + 30 * S, sy2 - 30 * S),
           (sx - 45 * S, sy2 - 18 * S)], fill=(255, 252, 244))
d.ellipse([sx - 150 * S, sy2 + 78 * S, sx + 190 * S, sy2 + 128 * S], fill=(255, 253, 247))  # spilled flour
for _ in range(46):
    fx, fy = sx + rng.gauss(0, 95 * S), sy2 + 100 * S + rng.gauss(0, 12 * S)
    r = rng.uniform(2, 7) * S
    d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, 200))

# mixing bowl + eggs, bottom right
bx, by = W * .855, H * .885
d.pieslice([bx - 105 * S, by - 80 * S, bx + 105 * S, by + 95 * S], 0, 180, fill=(96, 165, 196), outline=(58, 112, 140))
d.ellipse([bx - 105 * S, by - 26 * S, bx + 105 * S, by + 26 * S], fill=(214, 238, 248), outline=(58, 112, 140), width=5 * S)
d.line([bx + 30 * S, by - 10 * S, bx + 120 * S, by - 95 * S], fill=(166, 104, 62), width=13 * S)  # spoon
for ex in (0.705, 0.755):
    d.ellipse([W * ex, H * .905, W * ex + 44 * S, H * .905 + 56 * S], fill=(255, 248, 232), outline=(206, 178, 140), width=4 * S)

# ================= THE ROBOT (big, centre) =================
cx = W * .50
# soft shadow
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([cx - 250 * S, H * .905, cx + 250 * S, H * .965], fill=(90, 50, 25, 110))
img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(16 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

body_top, body_bot = H * .605, H * .925
bw = 205 * S
# little legs/feet
for fx in (-95, 95):
    d.rounded_rectangle([cx + (fx - 34) * S, body_bot - 30 * S, cx + (fx + 34) * S, body_bot + 26 * S],
                        18 * S, fill=(70, 84, 96))
    d.rounded_rectangle([cx + (fx - 52) * S, body_bot + 8 * S, cx + (fx + 52) * S, body_bot + 40 * S],
                        16 * S, fill=(52, 64, 76))
# body: rounded cream shell with mint belly panel
d.rounded_rectangle([cx - bw, body_top, cx + bw, body_bot], 120 * S,
                    fill=(250, 243, 226), outline=(150, 128, 96), width=7 * S)
d.rounded_rectangle([cx - bw + 34 * S, body_top + 120 * S, cx + bw - 34 * S, body_bot - 36 * S],
                    90 * S, fill=(168, 216, 196))
# apron (flour-dusted) over the belly
d.polygon([(cx - 128 * S, body_top + 96 * S), (cx + 128 * S, body_top + 96 * S),
           (cx + 158 * S, body_bot - 52 * S), (cx - 158 * S, body_bot - 52 * S)],
          fill=(255, 252, 246), outline=(196, 176, 146))
d.line([cx - 128 * S, body_top + 96 * S, cx - 60 * S, body_top + 6 * S], fill=(196, 176, 146), width=9 * S)
d.line([cx + 128 * S, body_top + 96 * S, cx + 60 * S, body_top + 6 * S], fill=(196, 176, 146), width=9 * S)
d.rounded_rectangle([cx - 62 * S, body_bot - 168 * S, cx + 62 * S, body_bot - 88 * S], 16 * S,
                    outline=(196, 176, 146), width=6 * S)  # apron pocket
# heart badge on apron
hx, hy, hr = cx, body_top + 178 * S, 30 * S
d.ellipse([hx - hr, hy - hr * .8, hx, hy + hr * .35], fill=(231, 111, 81))
d.ellipse([hx, hy - hr * .8, hx + hr, hy + hr * .35], fill=(231, 111, 81))
d.polygon([(hx - hr * .92, hy), (hx + hr * .92, hy), (hx, hy + hr * 1.25)], fill=(231, 111, 81))

# arms raised, hoisting the board (drawn before board, hands after)
shoulder_y = body_top + 78 * S
hand_l, hand_r = (cx - 268 * S, H * .322), (cx + 268 * S, H * .322)
for sxn, hand in [(-1, hand_l), (1, hand_r)]:
    elbow = (cx + sxn * 300 * S, H * .505)
    d.line([(cx + sxn * (bw - 18 * S), shoulder_y), elbow], fill=(120, 196, 176), width=52 * S)
    d.line([elbow, hand], fill=(120, 196, 176), width=46 * S)
    d.ellipse([elbow[0] - 30 * S, elbow[1] - 30 * S, elbow[0] + 30 * S, elbow[1] + 30 * S], fill=(96, 172, 152))

# head: big dome, one glowing squinting eye of pride
head_cy, hr2 = H * .472, 158 * S
d.ellipse([cx - hr2, head_cy - hr2, cx + hr2, head_cy + hr2],
          fill=(250, 243, 226), outline=(150, 128, 96), width=7 * S)
# ear caps + antenna with a tiny wheat sprig
for sxn in (-1, 1):
    d.rounded_rectangle([cx + sxn * hr2 - 22 * S, head_cy - 42 * S, cx + sxn * hr2 + 22 * S, head_cy + 42 * S],
                        18 * S, fill=(231, 150, 96), outline=(170, 104, 62), width=5 * S)
d.line([cx, head_cy - hr2, cx, head_cy - hr2 - 62 * S], fill=(120, 100, 76), width=10 * S)
for k in range(5):  # wheat grains
    gy = head_cy - hr2 - 58 * S - k * 20 * S
    for sxn in (-1, 1):
        d.ellipse([cx + sxn * 8 * S - 13 * S, gy - 22 * S, cx + sxn * 8 * S + 13 * S, gy + 8 * S],
                  fill=(240, 190, 96), outline=(196, 146, 64), width=3 * S)
# face screen
d.rounded_rectangle([cx - 128 * S, head_cy - 96 * S, cx + 128 * S, head_cy + 104 * S], 62 * S, fill=(44, 58, 68))
# left eye: big glowing, squinting with pride (happy arc over bright eye)
ex, ey = cx - 58 * S, head_cy - 18 * S
d.ellipse([ex - 34 * S, ey - 40 * S, ex + 34 * S, ey + 40 * S], fill=(255, 214, 92))
d.ellipse([ex - 15 * S, ey - 18 * S, ex + 15 * S, ey + 22 * S], fill=(52, 44, 30))
d.ellipse([ex - 22 * S, ey - 32 * S, ex - 4 * S, ey - 14 * S], fill=(255, 255, 255))
d.arc([ex - 44 * S, ey - 62 * S, ex + 44 * S, ey + 6 * S], 200, 340, fill=(255, 240, 190), width=13 * S)  # proud squint lid
# right eye: squeezed shut in delight
ex2 = cx + 58 * S
d.arc([ex2 - 36 * S, ey - 30 * S, ex2 + 36 * S, ey + 34 * S], 15, 165, fill=(255, 214, 92), width=14 * S)
# open proud grin
d.pieslice([cx - 44 * S, head_cy + 18 * S, cx + 44 * S, head_cy + 96 * S], 8, 172, fill=(255, 240, 214))
d.arc([cx - 44 * S, head_cy + 18 * S, cx + 44 * S, head_cy + 96 * S], 8, 172, fill=(255, 214, 92), width=8 * S)
# rosy cheeks
for sxn in (-1, 1):
    d.ellipse([cx + sxn * 104 * S - 30 * S, head_cy + 34 * S, cx + sxn * 104 * S + 30 * S, head_cy + 72 * S],
              fill=(244, 150, 130, 190))

# flour dust: face, head, apron, body — it lost the fight with the bag
for _ in range(150):
    zone = rng.random()
    if zone < .30:
        fx, fy = cx + rng.gauss(0, 105 * S), head_cy + rng.gauss(38 * S, 62 * S)
        r = rng.uniform(2, 8) * S
        d.ellipse([fx - r, fy - r * .7, fx + r, fy + r * .7], fill=(255, 255, 255, rng.randint(70, 160)))
        continue
    elif zone < .72:
        fx, fy = cx + rng.gauss(0, 110 * S), body_top + 210 * S + rng.gauss(0, 105 * S)
    else:
        fx, fy = cx + rng.gauss(0, 165 * S), body_top + rng.gauss(60 * S, 130 * S)
    r = rng.uniform(3, 15) * S
    d.ellipse([fx - r, fy - r * .7, fx + r, fy + r * .7], fill=(255, 255, 255, rng.randint(90, 215)))
# one big flour handprint on the apron
px, py = cx - 92 * S, body_bot - 215 * S
d.ellipse([px - 26 * S, py - 20 * S, px + 26 * S, py + 30 * S], fill=(255, 255, 255, 225))
for k, ang in enumerate([-0.9, -0.45, 0.0, 0.45, 0.9]):
    fx2, fy2 = px + math.sin(ang) * 40 * S, py - 34 * S - math.cos(ang) * 14 * S
    d.ellipse([fx2 - 9 * S, fy2 - 16 * S, fx2 + 9 * S, fy2 + 16 * S], fill=(255, 255, 255, 225))

# ================= THE LOPSIDED LOAF on its board =================
board_y = H * .302
d.rounded_rectangle([cx - 330 * S, board_y, cx + 330 * S, board_y + 30 * S], 15 * S,
                    fill=(196, 138, 84), outline=(146, 96, 54), width=6 * S)
d.ellipse([cx + 268 * S, board_y + 4 * S, cx + 292 * S, board_y + 26 * S], fill=(146, 96, 54))  # board hole
# loaf: tall proud left, sagging right that droops over the board edge
loaf = [(cx - 248 * S, board_y), (cx - 268 * S, board_y - 86 * S), (cx - 238 * S, board_y - 168 * S),
        (cx - 160 * S, board_y - 216 * S), (cx - 40 * S, board_y - 234 * S), (cx + 70 * S, board_y - 214 * S),
        (cx + 155 * S, board_y - 168 * S), (cx + 222 * S, board_y - 104 * S), (cx + 272 * S, board_y - 38 * S),
        (cx + 296 * S, board_y + 40 * S), (cx + 256 * S, board_y + 64 * S), (cx + 224 * S, board_y + 4 * S),
        (cx + 120 * S, board_y), (cx - 60 * S, board_y)]
d.polygon(loaf, fill=(222, 158, 84), outline=(166, 104, 48), width=5 * S)
# sagging belly drooping over the front edge of the board (the lopsided joke)
d.polygon([(cx + 118 * S, board_y - 6 * S), (cx + 226 * S, board_y - 6 * S),
           (cx + 238 * S, board_y + 52 * S), (cx + 196 * S, board_y + 88 * S),
           (cx + 148 * S, board_y + 78 * S), (cx + 122 * S, board_y + 38 * S)],
          fill=(214, 146, 76), outline=(166, 104, 48), width=5 * S)
d.arc([cx + 140 * S, board_y + 18 * S, cx + 222 * S, board_y + 84 * S], 20, 160,
      fill=(246, 196, 128), width=10 * S)
# crust shading + pale flour top
d.polygon([(cx - 205 * S, board_y - 196 * S), (cx - 90 * S, board_y - 228 * S), (cx + 30 * S, board_y - 214 * S),
           (cx + 130 * S, board_y - 168 * S), (cx + 60 * S, board_y - 128 * S), (cx - 80 * S, board_y - 140 * S),
           (cx - 170 * S, board_y - 138 * S)], fill=(246, 214, 160))
for _ in range(120):  # flour dusting on crust
    fx = cx + rng.gauss(-30 * S, 130 * S)
    fy = board_y - 185 * S + rng.gauss(0, 34 * S) + abs(fx - cx) * .18
    r = rng.uniform(2, 8) * S
    d.ellipse([fx - r, fy - r * .6, fx + r, fy + r * .6], fill=(255, 250, 238, rng.randint(90, 200)))
# score slashes (the ear that flopped)
for k, (ox, oy, ln) in enumerate([(-150, -196, 96), (-38, -212, 110), (74, -182, 92)]):
    x0, y0 = cx + ox * S, board_y + oy * S
    d.line([x0, y0, x0 + ln * S, y0 + 30 * S], fill=(255, 240, 206), width=17 * S)
    d.line([x0, y0 + 12 * S, x0 + ln * S, y0 + 42 * S], fill=(186, 120, 58), width=7 * S)
# sagging drip highlight + a crack
d.arc([cx + 196 * S, board_y - 70 * S, cx + 292 * S, board_y + 58 * S], 300, 95, fill=(246, 196, 128), width=12 * S)
d.line([cx + 168 * S, board_y - 96 * S, cx + 196 * S, board_y - 40 * S, cx + 182 * S, board_y + 2 * S],
       fill=(166, 104, 48), width=6 * S)
# hands gripping board ends
for hand in (hand_l, hand_r):
    d.ellipse([hand[0] - 40 * S, hand[1] - 34 * S, hand[0] + 40 * S, hand[1] + 40 * S],
              fill=(250, 243, 226), outline=(150, 128, 96), width=6 * S)
    for k in (-1, 0, 1):
        d.line([hand[0] + k * 22 * S, hand[1] - 30 * S, hand[0] + k * 22 * S, hand[1] + 6 * S],
               fill=(150, 128, 96), width=6 * S)

# steam curls + sparkles of pride
for ox in (-110, 110):
    pts = [(cx + (ox + math.sin(t / 9) * 20) * S, board_y - (248 + t * 3.2) * S) for t in range(20)]
    d.line(pts, fill=(255, 255, 255, 165), width=11 * S)
for _ in range(26):
    px2, py2 = cx + rng.gauss(0, 300 * S), H * .30 + rng.gauss(0, 150 * S)
    r = rng.uniform(7, 17) * S
    d.polygon([(px2, py2 - r), (px2 + r * .28, py2 - r * .28), (px2 + r, py2), (px2 + r * .28, py2 + r * .28),
               (px2, py2 + r), (px2 - r * .28, py2 + r * .28), (px2 - r, py2), (px2 - r * .28, py2 - r * .28)],
              fill=(255, 206, 84, 235))
# floating flour motes
for _ in range(90):
    fx, fy = rng.uniform(0, W), rng.uniform(H * .08, H * .85)
    r = rng.uniform(1.5, 4.5) * S
    d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, rng.randint(60, 150)))

out = img.resize((1024, 1024), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "entry.png")
os.makedirs(os.path.dirname(path), exist_ok=True)
out.save(path, optimize=True)
print(path, out.size, os.path.getsize(path))
