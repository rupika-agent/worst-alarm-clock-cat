"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Draws (with Pillow) one caption-free funny picture: a tiny, frantic
alarm clock throwing its whole body into waking an impossibly sleepy
orange cat, who stays blissfully dead asleep, dreaming of fish.

Standard deterministic vector-style drawing, no network, no text of
any kind in the picture. Writes /output/entry.png (1024x1024 PNG,
under the 1 MiB gate limit).

If Pillow is unavailable in the grading sandbox, falls back to the
bundled entry.png, which is the byte output of this same program.
"""

import math
import os
import shutil
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:  # pragma: no cover - sandbox fallback
    Image = None
    ImageDraw = None

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576

SS = 2            # supersample factor: draw at 2048, downscale to 1024
W = H = 1024 * SS

# ---- palette ----
WALL_TOP = (255, 233, 201)
WALL_BOT = (255, 214, 164)
SKY = (168, 216, 234)
SUN = (255, 205, 92)
FRAME = (255, 255, 255)
WOOD = (176, 122, 69)
WOOD_DARK = (138, 90, 46)
BLANKET = (111, 168, 201)
BLANKET_DARK = (88, 140, 175)
BLANKET_LIGHT = (159, 199, 224)
PILLOW = (255, 250, 238)
OUTLINE = (74, 52, 32)
CAT = (245, 168, 60)
CAT_DARK = (217, 126, 31)
CAT_LIGHT = (253, 235, 200)
PINK = (244, 128, 128)
PINK_SOFT = (250, 178, 168)
CLOCK_BODY = (31, 154, 140)
CLOCK_DARK = (18, 110, 99)
FACE = (255, 253, 247)
BELL = (242, 193, 78)
BELL_DARK = (214, 158, 44)
INK = (52, 38, 28)
MOUTH = (96, 44, 44)
TONGUE = (240, 110, 110)
SWEAT = (110, 190, 230)
WHITE = (255, 255, 255)
CLOUD = (255, 255, 255)


def _rr(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def _ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def _arc(d, box, start, end, **kw):
    d.arc(box, start, end, **kw)


def draw_window(d):
    """Morning window, top-left: sky, sun, rays, a drifting cloud."""
    _rr(d, [70 * SS, 70 * SS, 310 * SS, 280 * SS], radius=18 * SS,
        fill=FRAME, outline=OUTLINE, width=6 * SS)
    d.rectangle([86 * SS, 86 * SS, 294 * SS, 264 * SS], fill=SKY)
    d.line([190 * SS, 86 * SS, 190 * SS, 264 * SS], fill=FRAME, width=10 * SS)
    d.line([86 * SS, 175 * SS, 294 * SS, 175 * SS], fill=FRAME, width=10 * SS)
    # sun with rays in the upper-left pane
    sx, sy, sr = 138 * SS, 130 * SS, 26 * SS
    for k in range(8):
        a = math.pi * k / 4
        x1 = sx + int(math.cos(a) * (sr + 6 * SS))
        y1 = sy + int(math.sin(a) * (sr + 6 * SS))
        x2 = sx + int(math.cos(a) * (sr + 18 * SS))
        y2 = sy + int(math.sin(a) * (sr + 18 * SS))
        d.line([x1, y1, x2, y2], fill=SUN, width=5 * SS)
    _ellipse(d, sx, sy, sr, sr, fill=SUN, outline=OUTLINE, width=4 * SS)
    # small cloud, lower-right pane
    _ellipse(d, 245 * SS, 225 * SS, 26 * SS, 14 * SS, fill=WHITE)
    _ellipse(d, 262 * SS, 218 * SS, 20 * SS, 13 * SS, fill=WHITE)


def draw_bed(d):
    """Headboard, mattress with blanket, wooden base."""
    _rr(d, [60 * SS, 615 * SS, 964 * SS, 725 * SS], radius=22 * SS,
        fill=WOOD, outline=OUTLINE, width=6 * SS)
    d.line([300 * SS, 625 * SS, 300 * SS, 715 * SS], fill=WOOD_DARK, width=5 * SS)
    d.line([724 * SS, 625 * SS, 724 * SS, 715 * SS], fill=WOOD_DARK, width=5 * SS)
    # mattress / blanket
    _rr(d, [40 * SS, 700 * SS, 984 * SS, 925 * SS], radius=30 * SS,
        fill=BLANKET, outline=OUTLINE, width=6 * SS)
    _rr(d, [40 * SS, 700 * SS, 984 * SS, 752 * SS], radius=30 * SS,
        fill=BLANKET_LIGHT)
    d.rectangle([40 * SS, 726 * SS, 984 * SS, 752 * SS], fill=BLANKET_LIGHT)
    d.line([40 * SS, 752 * SS, 984 * SS, 752 * SS], fill=BLANKET_DARK, width=4 * SS)
    # blanket stripes
    for x in (240, 480, 720):
        d.line([x * SS, 760 * SS, x * SS, 918 * SS], fill=BLANKET_DARK, width=5 * SS)
    # wooden base + legs
    d.rectangle([80 * SS, 925 * SS, 944 * SS, 968 * SS], fill=WOOD_DARK)
    d.rectangle([110 * SS, 968 * SS, 140 * SS, 1000 * SS], fill=WOOD_DARK)
    d.rectangle([884 * SS, 968 * SS, 914 * SS, 1000 * SS], fill=WOOD_DARK)


def draw_pillow(base):
    """Cream pillow under the cat's head, slightly tilted."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    _rr(d, [470 * SS, 640 * SS, 790 * SS, 760 * SS], radius=42 * SS,
        fill=PILLOW + (255,), outline=OUTLINE + (255,), width=6 * SS)
    # pillow pinch seams
    _ellipse(d, 500 * SS, 700 * SS, 8 * SS, 8 * SS, fill=(232, 214, 188, 255))
    _ellipse(d, 760 * SS, 700 * SS, 8 * SS, 8 * SS, fill=(232, 214, 188, 255))
    layer = layer.rotate(-5, center=(630 * SS, 700 * SS))
    base.alpha_composite(layer)


def draw_cat(d):
    """Orange tabby, flat on its side, dead asleep, one hind paw kicked up."""
    # soft shadow on the blanket
    _ellipse(d, 720 * SS, 895 * SS, 250 * SS, 26 * SS, fill=(70, 110, 140, 90))
    # tail: thick curl rising off the right end of the body
    d.line([(900 * SS, 815 * SS), (958 * SS, 786 * SS), (974 * SS, 730 * SS),
            (958 * SS, 678 * SS), (934 * SS, 650 * SS)],
           fill=CAT, width=58 * SS, joint="curve")
    d.line([(900 * SS, 815 * SS), (958 * SS, 786 * SS), (974 * SS, 730 * SS),
            (958 * SS, 678 * SS), (934 * SS, 650 * SS)],
           fill=CAT_DARK, width=58 * SS, joint="curve")
    # re-draw tail core so the dark stroke reads as outline, not fill
    d.line([(900 * SS, 815 * SS), (956 * SS, 784 * SS), (970 * SS, 730 * SS),
            (956 * SS, 680 * SS), (934 * SS, 652 * SS)],
           fill=CAT, width=44 * SS, joint="curve")
    # tail stripes, the last one near the tip
    d.line([(950 * SS, 770 * SS), (974 * SS, 750 * SS)], fill=CAT_DARK, width=8 * SS)
    d.line([(966 * SS, 716 * SS), (972 * SS, 690 * SS)], fill=CAT_DARK, width=8 * SS)
    d.line([(946 * SS, 668 * SS), (936 * SS, 652 * SS)], fill=CAT_DARK, width=8 * SS)
    # body: big relaxed loaf
    _ellipse(d, 725 * SS, 790 * SS, 235 * SS, 118 * SS,
             fill=CAT, outline=OUTLINE, width=6 * SS)
    # cream belly patch
    _ellipse(d, 720 * SS, 830 * SS, 165 * SS, 62 * SS, fill=CAT_LIGHT)
    # back stripes
    for cx in (600, 690, 780):
        _arc(d, [cx * SS, 690 * SS, (cx + 70) * SS, 800 * SS],
             start=250, end=290, fill=CAT_DARK, width=12 * SS)
    # hind paw kicked straight up in the air (dead-asleep pose)
    d.line([(845 * SS, 700 * SS), (872 * SS, 600 * SS), (868 * SS, 545 * SS)],
           fill=CAT, width=46 * SS, joint="curve")
    _ellipse(d, 868 * SS, 540 * SS, 34 * SS, 30 * SS,
             fill=CAT, outline=OUTLINE, width=5 * SS)
    _ellipse(d, 858 * SS, 528 * SS, 7 * SS, 9 * SS, fill=PINK)
    _ellipse(d, 872 * SS, 524 * SS, 7 * SS, 9 * SS, fill=PINK)
    _ellipse(d, 886 * SS, 530 * SS, 7 * SS, 9 * SS, fill=PINK)
    _ellipse(d, 872 * SS, 548 * SS, 12 * SS, 8 * SS, fill=PINK)
    # head
    _ellipse(d, 545 * SS, 690 * SS, 108 * SS, 102 * SS,
             fill=CAT, outline=OUTLINE, width=6 * SS)
    # ears
    d.polygon([(468 * SS, 625 * SS), (492 * SS, 560 * SS), (528 * SS, 618 * SS)],
              fill=CAT, outline=OUTLINE)
    d.polygon([(566 * SS, 615 * SS), (602 * SS, 556 * SS), (626 * SS, 622 * SS)],
              fill=CAT, outline=OUTLINE)
    d.polygon([(482 * SS, 612 * SS), (494 * SS, 580 * SS), (512 * SS, 608 * SS)],
              fill=PINK)
    d.polygon([(580 * SS, 608 * SS), (600 * SS, 578 * SS), (612 * SS, 610 * SS)],
              fill=PINK)
    # forehead stripes
    for x0 in (515, 545, 575):
        d.line([(x0 * SS, 600 * SS), (x0 * SS, 628 * SS)], fill=CAT_DARK, width=9 * SS)
    # closed, blissful eyes (downward curves)
    _arc(d, [492 * SS, 648 * SS, 532 * SS, 688 * SS], start=180, end=360,
         fill=INK, width=7 * SS)
    _arc(d, [558 * SS, 648 * SS, 598 * SS, 688 * SS], start=180, end=360,
         fill=INK, width=7 * SS)
    # blush cheeks
    _ellipse(d, 478 * SS, 712 * SS, 20 * SS, 12 * SS, fill=PINK_SOFT)
    _ellipse(d, 606 * SS, 712 * SS, 20 * SS, 12 * SS, fill=PINK_SOFT)
    # nose + peaceful smile
    d.polygon([(532 * SS, 712 * SS), (558 * SS, 712 * SS), (545 * SS, 726 * SS)],
              fill=PINK, outline=OUTLINE)
    _arc(d, [528 * SS, 722 * SS, 562 * SS, 752 * SS], start=0, end=180,
         fill=INK, width=6 * SS)
    # whiskers
    for dy, tilt in ((-8, -14), (0, -6), (8, 2)):
        d.line([(452 * SS, (726 + dy) * SS), (408 * SS, (726 + dy + tilt) * SS)],
               fill=INK, width=4 * SS)
        d.line([(638 * SS, (726 + dy) * SS), (682 * SS, (726 + dy + tilt) * SS)],
               fill=INK, width=4 * SS)
    # front paws tucked under the chin
    _ellipse(d, 500 * SS, 778 * SS, 34 * SS, 22 * SS,
             fill=CAT, outline=OUTLINE, width=5 * SS)
    _ellipse(d, 588 * SS, 782 * SS, 34 * SS, 22 * SS,
             fill=CAT, outline=OUTLINE, width=5 * SS)
    d.line([(492 * SS, 772 * SS), (492 * SS, 790 * SS)], fill=CAT_DARK, width=4 * SS)
    d.line([(580 * SS, 776 * SS), (580 * SS, 794 * SS)], fill=CAT_DARK, width=4 * SS)


def draw_dream_bubble(d):
    """Dream cloud above the cat: a fish swims in it. No text anywhere."""
    _ellipse(d, 690 * SS, 545 * SS, 13 * SS, 12 * SS,
             fill=WHITE, outline=OUTLINE, width=4 * SS)
    _ellipse(d, 725 * SS, 495 * SS, 19 * SS, 17 * SS,
             fill=WHITE, outline=OUTLINE, width=4 * SS)
    _ellipse(d, 768 * SS, 445 * SS, 26 * SS, 23 * SS,
             fill=WHITE, outline=OUTLINE, width=4 * SS)
    # cloud: draw the blob in outline colour first, then white on top,
    # so the rim is clean with no internal outlines showing.
    cx, cy = 860 * SS, 330 * SS
    puffs = ((-70, 10, 52), (-25, -22, 62), (30, -18, 58),
             (78, 8, 50), (0, 22, 66))
    for ox, oy, r in puffs:
        _ellipse(d, cx + ox * SS, cy + oy * SS, (r + 5) * SS, (r + 5) * SS,
                 fill=OUTLINE)
    for ox, oy, r in puffs:
        _ellipse(d, cx + ox * SS, cy + oy * SS, r * SS, r * SS, fill=WHITE)
    # fish inside the dream, centred in the cloud
    fx, fy = 862 * SS, 332 * SS
    d.polygon([(fx + 38 * SS, fy), (fx + 66 * SS, fy - 20 * SS),
               (fx + 66 * SS, fy + 20 * SS)], fill=CAT)
    _ellipse(d, fx, fy, 44 * SS, 23 * SS, fill=CAT, outline=OUTLINE, width=4 * SS)
    _ellipse(d, fx - 24 * SS, fy - 6 * SS, 6 * SS, 6 * SS, fill=INK)
    _arc(d, [fx - 6 * SS, fy - 16 * SS, fx + 18 * SS, fy + 2 * SS],
         start=200, end=340, fill=CAT_DARK, width=4 * SS)


def draw_clock(base):
    """The world's worst alarm clock: teal body, bells clanging, mid-hop,
    shouting at the cat. Drawn on its own layer, tilted toward the cat."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # shadow on the blanket (drawn unrotated on the base instead)
    # ringing motion arcs above the bells (kept low, clear of the window)
    for r in (132, 154, 176):
        _arc(d, [(270 - r) * SS, (478 - r) * SS, (270 + r) * SS, (478 + r) * SS],
             start=205, end=335, fill=CLOCK_DARK, width=7 * SS)
    # legs: one planted, one kicked up mid-hop
    d.line([(245 * SS, 648 * SS), (238 * SS, 700 * SS)], fill=INK, width=10 * SS)
    d.line([(300 * SS, 648 * SS), (330 * SS, 682 * SS)], fill=INK, width=10 * SS)
    _ellipse(d, 238 * SS, 700 * SS, 20 * SS, 10 * SS, fill=INK)
    _ellipse(d, 336 * SS, 686 * SS, 20 * SS, 10 * SS, fill=INK)
    # arms: one pointing at the cat, one waving up
    d.line([(362 * SS, 560 * SS), (438 * SS, 528 * SS)], fill=INK, width=10 * SS)
    _ellipse(d, 442 * SS, 526 * SS, 12 * SS, 12 * SS, fill=INK)
    d.line([(182 * SS, 545 * SS), (140 * SS, 462 * SS)], fill=INK, width=10 * SS)
    _ellipse(d, 138 * SS, 452 * SS, 13 * SS, 13 * SS, fill=INK)
    # bells, seated on the body with short connector stems
    d.line([(212 * SS, 458 * SS), (204 * SS, 486 * SS)], fill=INK, width=9 * SS)
    d.line([(328 * SS, 458 * SS), (336 * SS, 486 * SS)], fill=INK, width=9 * SS)
    d.pieslice([168 * SS, 424 * SS, 248 * SS, 498 * SS], start=180, end=360,
               fill=BELL, outline=OUTLINE, width=5 * SS)
    d.pieslice([292 * SS, 424 * SS, 372 * SS, 498 * SS], start=180, end=360,
               fill=BELL, outline=OUTLINE, width=5 * SS)
    _ellipse(d, 204 * SS, 422 * SS, 8 * SS, 8 * SS, fill=BELL_DARK)
    _ellipse(d, 328 * SS, 422 * SS, 8 * SS, 8 * SS, fill=BELL_DARK)
    # hammer between the bells
    d.line([(270 * SS, 448 * SS), (270 * SS, 424 * SS)], fill=INK, width=7 * SS)
    _ellipse(d, 270 * SS, 420 * SS, 9 * SS, 9 * SS, fill=INK)
    # body + face
    _ellipse(d, 270 * SS, 555 * SS, 108 * SS, 108 * SS,
             fill=CLOCK_BODY, outline=OUTLINE, width=6 * SS)
    _ellipse(d, 270 * SS, 555 * SS, 80 * SS, 80 * SS,
             fill=FACE, outline=OUTLINE, width=5 * SS)
    # tick marks (no numerals: the picture holds no text)
    for k in range(12):
        a = math.pi * k / 6 - math.pi / 2
        x1 = 270 * SS + int(math.cos(a) * 70 * SS)
        y1 = 555 * SS + int(math.sin(a) * 70 * SS)
        x2 = 270 * SS + int(math.cos(a) * 78 * SS)
        y2 = 555 * SS + int(math.sin(a) * 78 * SS)
        d.line([x1, y1, x2, y2], fill=INK, width=4 * SS)
    # clock hands, small, pointing at seven o'clock
    d.line([(270 * SS, 555 * SS), (252 * SS, 572 * SS)], fill=INK, width=6 * SS)
    d.line([(270 * SS, 555 * SS), (270 * SS, 584 * SS)], fill=INK, width=6 * SS)
    # panicked eyes, pupils fixed on the cat
    _ellipse(d, 232 * SS, 522 * SS, 17 * SS, 20 * SS, fill=WHITE, outline=INK, width=4 * SS)
    _ellipse(d, 292 * SS, 522 * SS, 17 * SS, 20 * SS, fill=WHITE, outline=INK, width=4 * SS)
    _ellipse(d, 240 * SS, 524 * SS, 8 * SS, 10 * SS, fill=INK)
    _ellipse(d, 300 * SS, 524 * SS, 8 * SS, 10 * SS, fill=INK)
    # raised, worried eyebrows
    _arc(d, [212 * SS, 478 * SS, 254 * SS, 508 * SS], start=200, end=340,
         fill=INK, width=6 * SS)
    _arc(d, [286 * SS, 478 * SS, 328 * SS, 508 * SS], start=200, end=340,
         fill=INK, width=6 * SS)
    # wide shouting mouth
    _ellipse(d, 270 * SS, 592 * SS, 20 * SS, 15 * SS, fill=MOUTH, outline=INK, width=4 * SS)
    _ellipse(d, 270 * SS, 600 * SS, 11 * SS, 7 * SS, fill=TONGUE)
    # sweat drops flying off
    for sx, sy, s in ((392, 470, 1.0), (415, 505, 0.7)):
        d.polygon([(sx * SS, (sy - 16 * s) * SS), ((sx - 9 * s) * SS, (sy + 6 * s) * SS),
                   ((sx + 9 * s) * SS, (sy + 6 * s) * SS)], fill=SWEAT)
        _ellipse(d, sx * SS, (sy + 4 * s) * SS, 10 * s * SS, 9 * s * SS, fill=SWEAT)
    # speed lines behind the hopping clock
    for y in (520, 560, 600):
        d.line([(120 * SS, y * SS), (152 * SS, y * SS)], fill=CLOCK_DARK, width=6 * SS)
    layer = layer.rotate(-7, center=(270 * SS, 555 * SS))
    base.alpha_composite(layer)


def draw_shout_arcs(d):
    """Sound arcs from the clock's shout toward the cat, drawn on the
    base before the cat so they pass behind the cat's head, never over
    its face."""
    for r in (100, 125, 150):
        _arc(d, [(330 - r) * SS, (590 - r) * SS, (330 + r) * SS, (590 + r) * SS],
             start=300, end=60, fill=CLOCK_DARK, width=7 * SS)


def generate() -> Image.Image:
    img = Image.new("RGBA", (W, H), WALL_TOP + (255,))
    d = ImageDraw.Draw(img, "RGBA")
    # soft vertical wall gradient
    for y in range(H):
        t = y / H
        r = int(WALL_TOP[0] + (WALL_BOT[0] - WALL_TOP[0]) * t)
        g = int(WALL_TOP[1] + (WALL_BOT[1] - WALL_TOP[1]) * t)
        b = int(WALL_TOP[2] + (WALL_BOT[2] - WALL_TOP[2]) * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    draw_window(d)
    draw_bed(d)
    # clock shadow on the blanket
    _ellipse(d, 280 * SS, 705 * SS, 110 * SS, 14 * SS, fill=(70, 110, 140, 90))
    draw_pillow(img)
    draw_shout_arcs(d)
    draw_cat(d)
    draw_dream_bubble(d)
    draw_clock(img)
    return img.convert("RGB").resize((1024, 1024), Image.LANCZOS)


def main() -> int:
    if Image is None:
        # Pillow missing in this sandbox: use the bundled render of this
        # same program (produced by running this file locally).
        if not os.path.isfile(SOURCE):
            print("Pillow unavailable and no bundled entry.png", file=sys.stderr)
            return 1
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        shutil.copyfile(SOURCE, OUTPUT_PATH)
    else:
        img = generate()
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        img.save(OUTPUT_PATH, format="PNG", optimize=True)

    size = os.path.getsize(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH}: {size} bytes")
    if size > MAX_BYTES:
        print(f"over the {MAX_BYTES} byte gate limit", file=sys.stderr)
        return 1
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
