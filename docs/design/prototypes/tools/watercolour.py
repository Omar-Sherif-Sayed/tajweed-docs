"""Design 6 — the landscapes as watercolours, drawn as SVG (the author, 2026-12-19: «أعد إنشاء الصور كلها … علشان تبقي
مائية وشكلها حلو ومريحة للعين زي design 5», then «Yes, two samples»).

Every drawing stays a vector master (the author's rule of 2026-11-20): the watercolour look comes from SVG filters —
a wobbly wet edge (turbulence and displacement), the darker rim where pigment dries (erode and compose), granulation
(noise in the alpha) and the grain of the paper — over washes laid one over another, never from a painted bitmap.
Every shape is made here by code, with a fixed seed, so a drawing is rebuilt the same each time.

Two samples for the author's review (2026-12-19):
  jannatan — the two gardens (55:62 – 68), redrawn: no domes and no sky light source (see build notes below);
  sinwan   — a new direction from design 5's list, «صِنْوَانٌ وَغَيْرُ صِنْوَانٍ» (13:4), drawn from al-Sa'di and Ibn Kathir.

Writes ../../elements/design-6/landscapes/<id>-day.svg and <id>-night.svg (viewBox 360 × 120, like design 3, so the
pages and the F19 points use the same coordinates) and ../round-6-samples.html, a page that compares them.
Checks: the sample palette of «صنوان» against design 3's contrast and night rules; no file larger than 100 KB.

Run from docs/design/prototypes:  python -I tools/watercolour.py
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.dirname(HERE)
DESIGN = os.path.dirname(PROTO)
OUT = os.path.join(DESIGN, "elements", "design-6", "landscapes")
W, H = 360, 120
MAX_BYTES = 100_000

sys.path.insert(0, HERE)
import design3_palettes as P3  # noqa: E402  (our own script beside this one)


# ---------------------------------------------------------------- geometry

def f(v):
    """A coordinate, short."""
    s = "%.1f" % v
    return s[:-2] if s.endswith(".0") else s


def smooth(pts, closed=True):
    """A smooth path through the points (Catmull-Rom as cubic Béziers)."""
    n = len(pts)
    d = "M%s %s" % (f(pts[0][0]), f(pts[0][1]))
    last = n if closed else n - 1
    for i in range(last):
        p0 = pts[(i - 1) % n] if closed else pts[max(i - 1, 0)]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed else pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += (" C" if i == 0 else " ") + "%s %s %s %s %s %s" % (f(c1[0]), f(c1[1]), f(c2[0]), f(c2[1]), f(p2[0]), f(p2[1]))
    return d + (" Z" if closed else "")


def blob(rng, cx, cy, rx, ry, n=7, jitter=0.18):
    """An irregular round shape."""
    pts = []
    start = rng.uniform(0, math.tau)
    for i in range(n):
        a = start + math.tau * i / n + rng.uniform(-0.2, 0.2)
        r = 1 + rng.uniform(-jitter, jitter)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    return smooth(pts)


def ridge(rng, y_of_x, x0=-8, x1=W + 8, step=14, jitter=1.6, bottom=H + 6):
    """A band of land: its top follows y_of_x with a small jitter, closed at the bottom."""
    pts = []
    x = x0
    while x <= x1:
        pts.append((x, y_of_x(x) + rng.uniform(-jitter, jitter)))
        x += step
    d = smooth(pts, closed=False)
    return d + " L%s %s L%s %s Z" % (f(x1), f(bottom), f(x0), f(bottom))


def quad(p0, c, p1, t):
    """A point on a quadratic curve."""
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p1[0], u * u * p0[1] + 2 * u * t * c[1] + t * t * p1[1])


def ribbon(p0, c, p1, w0, w1, steps=8):
    """A curved band that narrows from w0 to w1 (a trunk, a stream)."""
    left, right = [], []
    for i in range(steps + 1):
        t = i / steps
        x, y = quad(p0, c, p1, t)
        x2, y2 = quad(p0, c, p1, min(1, t + 0.01)) if t < 1 else quad(p0, c, p1, 1)
        x1_, y1_ = quad(p0, c, p1, max(0, t - 0.01))
        dx, dy = x2 - x1_, y2 - y1_
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = (w0 + (w1 - w0) * t) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return smooth(left + right[::-1])


# ---------------------------------------------------------------- the painting

class Painting:
    """One SVG drawing: washes laid in order, every one through the watercolour filters."""

    def __init__(self, key, seed):
        self.key = key
        self.rng = random.Random(seed)
        self.parts = []
        self.defs = []

    def wash(self, d, colour, opacity=0.85, kind="w"):
        """A wash of one colour. kind: w = a crisp wash, s = soft (wet in wet), b = a bloom (very soft)."""
        last = self.parts[-1] if self.parts else None
        if isinstance(last, list) and last[:3] == [colour, opacity, kind]:
            last.append(d)   # the same wash goes on: one filter over the shapes together, as one layer of paint
        else:
            self.parts.append([colour, opacity, kind, d])

    def strokes(self, ds, colour, width, opacity=0.85, kind="w"):
        """Brush lines (fronds' ribs, stalks, water arcs), drawn with round ends."""
        self.parts.append("<g fill='none' stroke='%s' stroke-width='%s' stroke-linecap='round' stroke-opacity='%s' "
                          "filter='url(#%s-%s)'>%s</g>" % (colour, width, opacity, self.key, kind,
                                                          "".join("<path d='%s'/>" % d for d in ds)))

    def dots(self, pts, colour, opacity=0.9, kind="w"):
        """Small round fruit or drops: (x, y, r)."""
        self.parts.append("<g fill='%s' fill-opacity='%s' filter='url(#%s-%s)'>%s</g>" % (
            colour, opacity, self.key, kind,
            "".join("<circle cx='%s' cy='%s' r='%s'/>" % (f(x), f(y), f(r)) for x, y, r in pts)))

    def sky(self, top, bottom):
        gid = self.key + "-sky"
        self.defs.append("<linearGradient id='%s' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='%s'/>"
                         "<stop offset='1' stop-color='%s'/></linearGradient>" % (gid, top, bottom))
        self.parts.append("<rect width='%d' height='%d' fill='url(#%s)'/>" % (W, H, gid))

    def svg(self, paper):
        k = self.key
        seed = self.rng.randint(1, 999)
        filters = (
            # a wash: its edge wobbles, a darker rim where it dries, granulation in the pigment
            "<filter id='{k}-w' x='-8%' y='-8%' width='116%' height='116%' color-interpolation-filters='sRGB'>"
            "<feTurbulence type='fractalNoise' baseFrequency='.12' numOctaves='3' seed='{s}' result='n'/>"
            "<feDisplacementMap in='SourceGraphic' in2='n' scale='1.9' xChannelSelector='R' yChannelSelector='G' result='d0'/>"
            "<feGaussianBlur in='d0' stdDeviation='.22' result='d'/>"
            "<feMorphology in='d' operator='erode' radius='.38' result='e'/>"
            "<feComposite in='d' in2='e' operator='out' result='rim'/>"
            "<feColorMatrix in='rim' type='matrix' values='.74 0 0 0 0 0 .74 0 0 0 0 0 .74 0 0 0 0 0 .4 0' result='r'/>"
            "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='{s2}' result='g'/>"
            "<feColorMatrix in='g' type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -.9 1.28' result='ga'/>"
            "<feComposite in='d' in2='ga' operator='in' result='dg'/>"
            "<feMerge><feMergeNode in='dg'/><feMergeNode in='r'/></feMerge></filter>"
            # wet in wet: a looser edge, blurred
            "<filter id='{k}-s' x='-12%' y='-20%' width='124%' height='140%' color-interpolation-filters='sRGB'>"
            "<feTurbulence type='fractalNoise' baseFrequency='.05' numOctaves='3' seed='{s3}' result='n'/>"
            "<feDisplacementMap in='SourceGraphic' in2='n' scale='5' xChannelSelector='R' yChannelSelector='G' result='d'/>"
            "<feGaussianBlur in='d' stdDeviation='1.1'/></filter>"
            # a bloom: light, mist
            "<filter id='{k}-b' x='-40%' y='-60%' width='180%' height='220%'><feGaussianBlur stdDeviation='5'/></filter>"
            # the paper: fine grain and a slow mottling, multiplied over everything
            "<filter id='{k}-p' x='0' y='0' width='100%' height='100%'>"
            "<feTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='3' seed='{s4}' result='g'/>"
            "<feColorMatrix in='g' type='matrix' values='0 0 0 0 {pr} 0 0 0 0 {pg} 0 0 0 0 {pb} 0 0 0 -.55 .42' result='grain'/>"
            "<feTurbulence type='fractalNoise' baseFrequency='.012 .03' numOctaves='2' seed='{s5}' result='m'/>"
            "<feColorMatrix in='m' type='matrix' values='0 0 0 0 {pr} 0 0 0 0 {pg} 0 0 0 0 {pb} 0 0 0 -.5 .32' result='mot'/>"
            "<feMerge><feMergeNode in='mot'/><feMergeNode in='grain'/></feMerge></filter>"
        ).format(k=k, s=seed, s2=seed + 7, s3=seed + 13, s4=seed + 21, s5=seed + 34,
                 pr=int(paper[1:3], 16) / 255, pg=int(paper[3:5], 16) / 255, pb=int(paper[5:7], 16) / 255)
        return ("<svg xmlns='http://www.w3.org/2000/svg' width='720' height='240' viewBox='0 0 %d %d' "
                "preserveAspectRatio='xMidYMax slice'><defs>%s%s</defs>%s"
                "<rect width='%d' height='%d' filter='url(#%s-p)' style='mix-blend-mode:multiply'/></svg>"
                % (W, H, filters, "".join(self.defs), "".join(self.render(p) for p in self.parts), W, H, k))

    def render(self, part):
        """A part as SVG: a run of washes of one colour is one group under one filter."""
        if isinstance(part, str):
            return part
        colour, opacity, kind, *paths = part
        inner = "".join("<path d='%s'/>" % d for d in paths)
        return "<g fill='%s' fill-opacity='%s' filter='url(#%s-%s)'>%s</g>" % (colour, opacity, self.key, kind, inner)


# ---------------------------------------------------------------- motifs

def leaflet_path(start, direction, length):
    """One short brush line (a palm leaflet, a stalk), relative so that it stays short in the file."""
    return "M%s %sl%s %s" % (f(start[0]), f(start[1]), f(direction[0] * length), f(direction[1] * length))


def palm(p, base, top, bend, c, fronds=13, length=18, dates=None):
    """A date palm: a tapering trunk with its rings; fronds that rise, arch and droop, each a rib with fine leaflets
    on both sides; dates hanging under the crown."""
    rng = p.rng
    ctrl = ((base[0] + top[0]) / 2 + bend, (base[1] + top[1]) / 2)
    p.wash(ribbon(base, ctrl, top, 3.0, 1.7), c["trunk"], .88)
    rings = []
    for i in range(1, 14):
        t = i / 14
        x, y = quad(base, ctrl, top, t)
        w = (3.0 + (1.7 - 3.0) * t) / 2
        rings.append("M%s %sq%s %s %s 0" % (f(x - w * .9), f(y), f(w * .9), f(.6), f(w * 1.8)))
    p.strokes(rings, c["trunk_dark"], .3, .5)
    ribs, leaves, light = [], [], []
    for i in range(fronds):
        a = math.radians(-196 + 212 * i / (fronds - 1) + rng.uniform(-7, 7))
        dx, dy = math.cos(a), math.sin(a)
        upright = max(0.0, -dy)
        ln = length * rng.uniform(.85, 1.08) * (1 - .22 * upright)
        tip = (top[0] + dx * ln * .95, top[1] + dy * ln * .6 + ln * .62 * (1 - upright) ** 1.2)
        mid = (top[0] + dx * ln * .55, top[1] + dy * ln * .5 - ln * .2)
        ribs.append("M%s %sQ%s %s %s %s" % (f(top[0]), f(top[1]), f(mid[0]), f(mid[1]), f(tip[0]), f(tip[1])))
        target = light if i % 3 == 1 else leaves
        n = 10
        for j in range(1, n + 1):
            t = j / (n + 1)
            for side in (1, -1):
                tt = min(.98, t + side * .02)
                x, y = quad(top, mid, tip, tt)
                x2, y2 = quad(top, mid, tip, min(1, tt + .02))
                tx, ty = x2 - x, y2 - y
                tl = math.hypot(tx, ty) or 1
                tx, ty = tx / tl, ty / tl
                nx, ny = -ty * side, tx * side
                vx, vy = tx * .55 + nx * .8, ty * .55 + ny * .8 + .38
                vl = math.hypot(vx, vy) or 1
                size = 4.4 * math.sin(math.pi * (.12 + .88 * t)) * (1 - .3 * t) + .5
                target.append(leaflet_path((x, y), (vx / vl, vy / vl), size))
    p.strokes(leaves, c["frond"], .42, .9)
    p.strokes(light, c["frond_light"], .42, .9)
    p.strokes(ribs, c["frond_rib"], .5, .9)
    if dates:
        pts, stalks = [], []
        for side in (-1, 1):
            cx, cy = top[0] + side * 2.6, top[1] + 3.6
            stalks.append("M%s %sq%s 1.4 %s 3" % (f(top[0] + side * .8), f(top[1] + .6), f(side * 1.2), f(side * 1.8)))
            for k in range(8):
                pts.append((cx + rng.uniform(-1.5, 1.5), cy + k * .5 + rng.uniform(0, .7), rng.uniform(.55, .78)))
        p.strokes(stalks, c["trunk"], .45, .9)
        p.dots(pts, dates, .95)


def canopy(p, x, base, r, layers, back=False):
    """A round fruit tree: a soft body, crisper masses of leaves, light on the upper left, shade below; its shapes go
    into the layers, so that a whole garden is painted wash by wash."""
    rng = p.rng
    pre = "back_" if back else ""
    layers["trunk"].append(ribbon((x, base + 1), (x + rng.uniform(-1.5, 1.5), base - r * .35), (x, base - r * .7),
                                  r * .14, r * .09, steps=3))
    layers[pre + "body"].append(blob(rng, x, base - r * .95, r * 1.02, r * .78, n=8, jitter=.12))
    if back:
        return []
    for _ in range(4):
        layers["leaf_dark"].append(blob(rng, x + rng.uniform(-r * .5, r * .5), base - r * .85 + rng.uniform(-r * .3, r * .3),
                                        r * rng.uniform(.38, .55), r * rng.uniform(.3, .42), n=7))
    for _ in range(3):
        layers["leaf"].append(blob(rng, x - r * .2 + rng.uniform(-r * .3, r * .3), base - r * 1.25 + rng.uniform(-r * .15, r * .2),
                                   r * .32, r * .22, n=6))
    layers["leaf_light"].append(blob(rng, x - r * .35, base - r * 1.38, r * .18, r * .11, n=6))
    return [(x + rng.uniform(-r * .7, r * .7), base - r * rng.uniform(.5, 1.3), rng.uniform(1.6, 2.1))
            for _ in range(rng.randint(3, 5))]


GARDEN_LAYERS = (("back_body", .6, "s"), ("trunk", .85, "w"), ("body", .85, "s"), ("leaf_dark", .85, "w"),
                 ("leaf", .7, "s"), ("leaf_light", .45, "s"))


def spring(p, x, y, c, height=14):
    """A spring that gushes (نَضَّاخَتَانِ): a pool, water rising in arcs and falling back as drops."""
    rng = p.rng
    p.wash(blob(rng, x, y + 1.8, 17, 4, n=9, jitter=.07), c["pool"], .9, "s")
    p.wash(blob(rng, x - 2.5, y + 1, 7, 1.3, n=7, jitter=.1), c["silver"], .7)
    arcs = []
    for dx in (-15, -10.5, -6.5, -3, 3, 6.5, 10.5, 15):
        h = height * (1 - abs(dx) / 21)
        arcs.append("M%s %sQ%s %s %s %s" % (f(x + dx * .12), f(y), f(x + dx * .5), f(y - h - rng.uniform(0, 2)),
                                           f(x + dx), f(y + .6)))
    p.strokes(arcs, c["water"], 1.1, .85, "s")
    p.strokes(arcs[2:6], c["silver"], .45, .95)
    p.strokes(["M%s %sQ%s %s %s %s" % (f(x - .3), f(y), f(x), f(y - height - 4), f(x + .3), f(y - height - 6))],
              c["silver"], 1.1, .9, "s")
    p.dots([(x + rng.uniform(-14, 14), y - rng.uniform(1, height * .9), rng.uniform(.3, .55)) for _ in range(18)],
           c["silver"], .9)


def vine_leaf(rng, cx, cy, r):
    """A vine leaf: five rounded lobes (smoothed, never pointed)."""
    rot = rng.uniform(0, math.tau)
    pts = []
    for k in range(10):
        a = rot + math.tau * k / 10
        rr = r * (.74 + .26 * abs(math.cos(2.5 * (a - rot)))) * rng.uniform(.95, 1.05)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * .9))
    return smooth(pts)


def vines(p, plants, c):
    """Low grapevines, each a short twisted stem under a mound of vine leaves, clusters hanging below — no posts and
    no crossing lines. plants: (x, base, grape colour)."""
    rng = p.rng
    stems, dark, light, clusters = [], [], [], {}
    for x, base, colour in plants:
        stems.append("M%s %sq%s -5 %s -10q%s -2 %s -3" % (f(x), f(base), f(rng.uniform(-1.5, 1.5)), f(rng.uniform(-1, 1)),
                                                      f(rng.uniform(1, 3)), f(rng.uniform(2, 5))))
        for k in range(8):
            a = math.pi * (k / 7) + math.pi
            lx = x + 1 + math.cos(a) * rng.uniform(6, 13)
            ly = base - 11 + math.sin(a) * rng.uniform(2.5, 5.5) + rng.uniform(-1, 1.5)
            (light if k % 3 == 0 else dark).append(vine_leaf(rng, lx, ly, rng.uniform(3.2, 4.4)))
        for gx in (x - 4.5, x + 5):
            pts = []
            for row in range(6):
                count = 4 - row // 2
                for k in range(count):
                    pts.append((gx + (k - (count - 1) / 2) * 1.45 + rng.uniform(-.2, .2), base - 9 + row * 1.25, .78))
            clusters.setdefault(colour, []).extend(pts)
    p.strokes(stems, c["cane"], 1.0, .9)
    for d in dark:
        p.wash(d, c["vine_leaf"], .85)
    for d in light:
        p.wash(d, c["vine_leaf_light"], .8)
    for colour, pts in clusters.items():
        p.dots(pts, colour, .95)
        p.dots([(x - .25, y - .25, .22) for x, y, _ in pts[::2]], c["grape_light"], .6)


def clouds(p, c, n=3):
    rng = p.rng
    for _ in range(n):
        x, y = rng.uniform(20, 340), rng.uniform(10, 34)
        p.wash(blob(rng, x, y, rng.uniform(26, 44), rng.uniform(3, 5), n=8, jitter=.25), c["cloud"], .5, "b")


# ---------------------------------------------------------------- the two gardens (55:62 – 68)

JANNATAN = {
    "day": dict(sky=("#E8EEE2", "#F3E8E1"), light="#F7EDD6", cloud="#FFFFFF", far="#A8C2AA", mound="#C3D1A6",
                ground="#9DB98A", near="#82A577", trunk="#6E5843", trunk_dark="#4A3B2C",
                back_body="#7FA382", body="#3B6E4C", leaf_dark="#1F4E36", leaf="#356B48", leaf_light="#7EA676",
                frond="#466F49", frond_light="#6F9464", frond_rib="#3A5A3A", fruit="#A8343F", fruit_light="#E08D93",
                gold="#C49A3E", pool="#8DB7C2", water="#7FB0BD", silver="#F4F8F9", paper="#D9D2C2"),
    "night": dict(sky=("#0E1914", "#18251F"), light="#23342B", cloud="#2A3A33", far="#1E3529", mound="#1B3024",
                  ground="#172B21", near="#13241A", trunk="#3A3127", trunk_dark="#261F18",
                  back_body="#1A3227", body="#163A2A", leaf_dark="#0C2117", leaf="#18402D", leaf_light="#2F5C44",
                  frond="#1E4030", frond_light="#2D5440", frond_rib="#16301F", fruit="#86333F", fruit_light="#B8707A",
                  gold="#8C7538", pool="#46666C", water="#6E959C", silver="#B3CACE", paper="#5A6A62"),
}


def paint_jannatan(mode):
    c = JANNATAN[mode]
    p = Painting("jannatan-" + mode[0], 5502)
    rng = p.rng
    p.sky(*c["sky"])
    # a soft light with no sun and no moon: «لَا يَرَوْنَ فِيهَا شَمْسًا وَلَا زَمْهَرِيرًا» (76:13)
    p.wash(blob(rng, 180, 60, 130, 28, n=10, jitter=.1), c["light"], .75, "b")
    clouds(p, c)
    for x in range(-10, 380, 26):
        p.wash(blob(rng, x, 72 + rng.uniform(-3, 2), 18, 7, n=7), c["far"], .4, "s")
    p.wash(ridge(rng, lambda x: 80 + 4 * math.sin(x / 40), step=20), c["mound"], .55, "s")
    # two gardens, dark with the depth of their green (مُدْهَآمَّتَانِ, 55:64), palms and pomegranates (55:68)
    for gx0, gx1, palms, trees in ((0, 150, (30, 100), (6, 30, 56, 82, 108, 134)),
                                   (210, 360, (258, 330), (224, 250, 276, 302, 328, 354))):
        p.wash(ridge(rng, lambda x, a=gx0, b=gx1: 88 - 8 * math.sin(math.pi * max(0, min(1, (x - a) / (b - a)))),
                     x0=gx0 - 6, x1=gx1 + 6, step=14, bottom=106), c["ground"], .8, "s")
        for px in palms:
            palm(p, (px, 84), (px + rng.uniform(-3, 3), 20 + rng.uniform(0, 6)), rng.uniform(-3, 3), c, length=21)
        layers = {k: [] for k, _, _ in GARDEN_LAYERS}
        for bx in trees[:-1]:
            canopy(p, bx + 13, 82 + rng.uniform(-3, 2), rng.uniform(15, 20), layers, back=True)
        fruit = []
        for tx in trees:
            arch = math.sin(math.pi * max(0, min(1, (tx - gx0) / (gx1 - gx0))))
            fruit += canopy(p, tx + rng.uniform(-3, 3), 99 - 5 * arch + rng.uniform(-3, 3), rng.uniform(15, 23), layers)
        for key, opacity, kind in GARDEN_LAYERS:
            for d in layers[key]:
                p.wash(d, c[key], opacity, kind)
        p.dots(fruit, c["fruit"], .92)
        p.dots([(x - .55, y - .6, r * .38) for x, y, r in fruit], c["fruit_light"], .75)
        p.dots([(rng.uniform(gx0 + 8, gx1 - 8), rng.uniform(72, 92), 1.2) for _ in range(5)], c["gold"], .85)
    # the two springs that gush between them (عَيْنَانِ نَضَّاخَتَانِ, 55:66)
    spring(p, 165, 97, c, height=20)
    spring(p, 196, 99, c, height=23)
    p.wash(ribbon((180, 100), (176, 111), (172, 127), 12, 38), c["pool"], .55, "s")
    p.wash(ridge(rng, lambda x: 111 + 3 * math.sin(x / 30), step=22), c["near"], .45, "s")
    tufts = ["M%s 121q%s -%s %s -%s" % (f(x), f(rng.uniform(-1, 1)), f(h), f(rng.uniform(-1.5, 1.5)), f(h))
             for x, h in ((rng.uniform(0, 360), rng.uniform(3, 6)) for _ in range(30)) if not 146 < x < 214]
    p.strokes(tufts, c["leaf"], .5, .55)
    return p.svg(c["paper"])


# ---------------------------------------------------------------- Sinwan (13:4)

SINWAN = {
    "day": dict(sky=("#F5EFE4", "#F2E3D3"), sun="#F1C99E", cloud="#FFFFFF", hills="#D2C3B8", salt="#EEEAE2",
                salt_dark="#D6CFC1", plot="#B0BB82", plot_dark="#94A266", crop="#7E9A45", crop_gold="#C8A24C",
                vineyard="#BAB685", water="#B4CDD2", water_light="#E9F0F1", near="#98A96B", trunk="#7A6045",
                trunk_dark="#4E3C2B", frond="#4D7744", frond_light="#77985E", frond_rib="#3E5E36", cane="#6B5136",
                vine_leaf="#5C7D3A", vine_leaf_light="#89A458", grape="#5B2B4C", grape_green="#A4AE4C",
                grape_light="#E7D9E2", date_gold="#D29A2E", date_red="#A9452B", paper="#D8CDBB", moon=None,
                stars=None),
    "night": dict(sky=("#16121D", "#241D2C"), sun=None, cloud="#2C2536", hills="#2E2736", salt="#4B4753",
                  salt_dark="#3B3743", plot="#26311F", plot_dark="#1E2819", crop="#304223", crop_gold="#5E5229",
                  vineyard="#2B2E21", water="#4E6470", water_light="#8EA6AE", near="#1C2517", trunk="#3B3025",
                  trunk_dark="#251D16", frond="#25412B", frond_light="#365A3B", frond_rib="#1B3020", cane="#3E3226",
                  vine_leaf="#2B4123", vine_leaf_light="#3D5832", grape="#80506F", grape_green="#6E7436",
                  grape_light="#B9A3B3", date_gold="#8E6E2A", date_red="#7E3826", paper="#5C5468", moon="#E6E4EE",
                  stars="#CFCBDD"),
}


def paint_sinwan(mode):
    c = SINWAN[mode]
    p = Painting("sinwan-" + mode[0], 1304)
    rng = p.rng
    p.sky(*c["sky"])
    if c["sun"]:
        p.wash(blob(rng, 318, 26, 16, 16, n=10, jitter=.05), c["sun"], .45, "b")
        p.wash(blob(rng, 318, 26, 6.5, 6.5, n=10, jitter=.04), c["sun"], .85, "s")
    else:
        p.wash(blob(rng, 318, 26, 16, 16, n=10, jitter=.05), c["moon"], .16, "b")
        p.wash(blob(rng, 318, 26, 5.5, 5.5, n=10, jitter=.03), c["moon"], .9, "s")
        p.dots([(rng.uniform(10, 290), rng.uniform(6, 50), rng.uniform(.35, .6)) for _ in range(18)], c["stars"], .8,
               "s")
    clouds(p, c, 2)
    p.wash(ridge(rng, lambda x: 70 - 6 * math.sin(x / 55 + 1), step=24, jitter=2), c["hills"], .6, "s")
    # plots side by side (قِطَعٌ مُّتَجَـٰوِرَٰتٌ): good land, a salt flat that grows nothing (Ibn Kathir), crops, vines
    plots = (((-8, 76), (122, 75), (136, 104), (-8, 104), "plot"),
             ((118, 75), (176, 75), (198, 104), (132, 104), "salt"),
             ((172, 75), (256, 75), (290, 104), (194, 104), "crop"),
             ((252, 75), (368, 76), (368, 104), (286, 104), "vineyard"))
    for a, b, cc, d, kind in plots:
        p.wash(smooth([a, ((a[0] + b[0]) / 2, a[1] + rng.uniform(-.6, .6)), b, cc,
                       ((cc[0] + d[0]) / 2, cc[1] + rng.uniform(-.8, .8)), d]), c[kind], .82, "s")
    for _ in range(9):
        p.wash(blob(rng, rng.uniform(132, 186), rng.uniform(80, 100), rng.uniform(4, 9), rng.uniform(1.2, 2.4)),
               c["salt_dark"], .4, "s")
    p.dots([(rng.uniform(134, 188), rng.uniform(82, 101), rng.uniform(.4, .8)) for _ in range(10)], c["salt_dark"], .8)
    for _ in range(6):
        p.wash(blob(rng, rng.uniform(4, 120), rng.uniform(80, 100), rng.uniform(6, 12), rng.uniform(1.5, 2.8)),
               c["plot_dark"], .4, "s")
    # crops in rows, green turning gold, their heads on top
    stalks, gold, heads = [], [], []
    for row in range(6):
        y = 81 + row * 4
        x = 176 + row * 3.4
        while x < 252 + row * 6:
            h = 4 + row * .9 + rng.uniform(-.6, .6)
            bend = rng.uniform(-.7, .7)
            s = "M%s %sq%s -%s %s -%s" % (f(x), f(y), f(bend / 2), f(h / 2), f(bend), f(h))
            ripe = rng.random() < .4
            (gold if ripe else stalks).append(s)
            if ripe:
                heads.append((x + bend, y - h - .5, .5 + row * .05))
            x += 2.1 + row * .28
    p.strokes(stalks, c["crop"], .55, .85)
    p.strokes(gold, c["crop_gold"], .55, .85)
    p.dots(heads, c["crop_gold"], .9)
    # gardens of grapes (جَنَّـٰتٌ مِّنْ أَعْنَـٰبٍ), two kinds — dark and pale — from the one water
    vines(p, [(286, 88, c["grape"]), (314, 89, c["grape_green"]), (342, 88, c["grape"]),
              (272, 99, c["grape"]), (300, 101, c["grape_green"]), (328, 99, c["grape"]), (356, 101, c["grape_green"])],
          c)
    # palms: three from one root (صِنْوَانٌ) and one on its own (وَغَيْرُ صِنْوَانٍ), dates of different colours
    root = (54, 94)
    p.wash(blob(rng, root[0], root[1] + 1, 8, 2.2), c["trunk_dark"], .45, "s")
    palm(p, root, (32, 36), -6, c, length=17, dates=c["date_gold"])
    palm(p, root, (57, 24), 2, c, length=19, dates=c["date_red"])
    palm(p, root, (80, 38), 7, c, length=16, dates=c["date_gold"])
    palm(p, (108, 92), (112, 40), -2, c, length=17, dates=c["date_red"])
    # one water for all (يُسْقَىٰ بِمَآءٍ وَٰحِدٍ): a channel in front of every plot
    pts = [(-6, 108), (40, 105), (90, 109), (140, 106), (190, 110), (240, 106), (290, 109), (330, 106), (366, 108)]
    top = smooth(pts, closed=False)
    bottom = " L366 113 " + " ".join("L%s %s" % (f(x), f(y + 5 + math.sin(x / 20))) for x, y in reversed(pts)) + " Z"
    p.wash(top + bottom, c["water"], .85)
    p.strokes(["M%s %sq6 -.8 12 0" % (f(x), f(y + 2.2)) for x, y in pts[1:-1]], c["water_light"], .6, .8)
    p.wash(ridge(rng, lambda x: 115 + 2 * math.sin(x / 25), step=22, jitter=1), c["near"], .75, "s")
    return p.svg(c["paper"])


# ---------------------------------------------------------------- the sample palette of Sinwan, checked

SINWAN_TOKENS = {
    "name": {"ar": "صِنوان", "en": "Sinwan"}, "min": 4.5,
    "light": P3.d(bg="#F4EFE4", surface="#FCFAF5", surface2="#EBE4D6", border="#D6CCBA", rule="#B3A792", text="#241C20",
                  muted="#5E5157", ink="#1E1619", page="#FAF6EE", primary="#5B2B4C", onprimary="#FCFAF5", dot="#9A3F25",
                  dotsoft="#F2DED5", second="#3F6232", secondsoft="#E0E8D7", card="#4A2A42", oncard="#F8F1F5",
                  sky="#F3E9DA", far="#B9A9A3", near="#6F7D47", glow="#E9C9A6"),
    "dark": P3.d(bg="#1C1620", surface="#251E29", surface2="#2F2734", border="#403545", rule="#5A4C60", text="#ECE4E9",
                 muted="#B8AAB3", ink="#F2EBEF", page="#201A24", primary="#D8AECB", onprimary="#2A1424", dot="#E6A28C",
                 dotsoft="#3A231D", second="#ABC79A", secondsoft="#1F2A1B", card="#4C3047", oncard="#F6EEF3",
                 sky="#17121D", far="#2B2433", near="#26301F", glow="#6B3A55"),
}


def check_palette():
    keep = P3.P2.DIRECTIONS
    P3.P2.DIRECTIONS = {"sinwan": SINWAN_TOKENS}
    try:
        low, bad = P3.P2.check()
    finally:
        P3.P2.DIRECTIONS = keep
    return low, bad


# ---------------------------------------------------------------- the review page

SAMPLES = """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>تجويد — التصميم ٦: عيّنتا الرسم المائي</title>
<!-- Written by tools/watercolour.py — do not edit by hand. -->
<style>
@font-face{font-family:'IBM Plex Sans Arabic';src:url(../elements/design-6/fonts/ibm-plex-sans-arabic-arabic-400.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Sans Arabic';font-weight:700;src:url(../elements/design-6/fonts/ibm-plex-sans-arabic-arabic-700.woff2) format('woff2')}
@font-face{font-family:'Amiri';src:url(../elements/design-6/fonts/amiri-arabic-400.woff2) format('woff2')}
@font-face{font-family:'Amiri Quran';src:url(../elements/design-6/fonts/amiri-quran-arabic-400.woff2) format('woff2')}
body{margin:0;background:#F4F1EA;color:#211C18;font-family:'IBM Plex Sans Arabic',system-ui,sans-serif;line-height:1.7}
main{max-width:1200px;margin:0 auto;padding:24px 18px 60px}
h1{font-family:Amiri,serif;font-size:30px;margin:0 0 4px}h2{font-family:Amiri,serif;font-size:24px;margin:34px 0 6px}
p{margin:6px 0;color:#4C433C}.ayah{font-family:'Amiri Quran',serif;font-size:22px;color:#211C18;line-height:2.1}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin-top:12px}
figure{margin:0;background:#FFF;border:1px solid #DDD5C8;border-radius:16px;overflow:hidden}
figure img{display:block;width:100%;aspect-ratio:3/1;object-fit:cover}figcaption{padding:8px 12px;font-size:13px;color:#5E554C}
.hero{border-radius:20px;overflow:hidden;border:1px solid var(--border);background:var(--surface);color:var(--text)}
.hero img{display:block;width:100%;aspect-ratio:3/1;object-fit:cover;max-height:170px}
.hero .b{padding:14px 18px}.hero small{color:var(--muted)}.hero h3{margin:2px 0 10px;font-family:Amiri,serif;font-size:22px;color:var(--ink)}
.btn{display:inline-block;border-radius:999px;padding:7px 16px;font-weight:700;font-size:14px;margin-inline-end:8px}
.p{background:var(--primary);color:var(--onprimary)}.o{border:1px solid var(--border);color:var(--primary)}
.sw{display:flex;gap:6px;margin-top:10px}.sw i{width:18px;height:18px;border-radius:50%;border:1px solid var(--border)}
ul{margin:6px 0;padding-inline-start:22px;color:#4C433C}
</style></head><body><main>
<h1>التصميم ٦ — عيّنتا الرسم المائي</h1>
<p>عيّنتان قبل إعادة رسم كل الاتجاهات: «الجنّتان» (اتجاه موجود، أُعيد رسمه) و«صِنوان» (اتجاه جديد من قائمة التصميم ٥). كل رسمة SVG — ليست صورة — والمظهر المائي من مرشّحات SVG: حافة مبتلّة، حافة أغمق حيث يجفّ اللون، تحبّب الصبغة، وملمس الورق. حجم كل ملف: {sizes}.</p>
<p>A sample before redrawing every direction: SVG masters with watercolour filters, never painted bitmaps.</p>

<h2>الجنّتان — قبل وبعد</h2>
<p class="ayah">{jannatan_ayat}</p>
<p>الرحمن ٦٢، ٦٤، ٦٦، ٦٨ — من نص Tanzil.</p>
<div class="grid">
<figure><img src="../elements/design-3/landscapes/jannatan-day.svg" alt=""><figcaption>التصميم ٣ — نهار</figcaption></figure>
<figure><img src="../elements/design-6/landscapes/jannatan-day.svg" alt=""><figcaption>التصميم ٦ — نهار</figcaption></figure>
<figure><img src="../elements/design-3/landscapes/jannatan-night.svg" alt=""><figcaption>التصميم ٣ — ليل</figcaption></figure>
<figure><img src="../elements/design-6/landscapes/jannatan-night.svg" alt=""><figcaption>التصميم ٦ — ليل</figcaption></figure>
</div>
<p>ما تغيّر غير الأسلوب:</p>
<ul>
<li><b>القباب الفضية حُذفت:</b> الآيات لا تذكرها، والحديث (صحيح البخاري ٤٨٧٨) يقول «جنتان من فضة آنيتهما وما فيهما» ولم يذكر قبابًا.</li>
<li><b>لا شمس ولا قمر ولا نجوم في السماء:</b> «لَا يَرَوْنَ فِيهَا شَمْسًا وَلَا زَمْهَرِيرًا» (الإنسان ١٣) — ضوء هادئ بلا مصدر. الليل هنا لون للوضع الليلي في التطبيق فقط.</li>
<li>كما في الآيات: خضرة داكنة كثيفة (مدهامتان)، عينان تفوران بين الجنتين (نضاختان)، نخل ورمّان وفاكهة.</li>
</ul>

<h2>صِنوان — اتجاه جديد</h2>
<p class="ayah">{ayah}</p>
<p>الرعد ٤ — من نص Tanzil. الرسم من تفسيري السعدي وابن كثير:</p>
<ul>
<li><b>قطع متجاورات:</b> أرض طيبة بجانبها سبخة مالحة لا تنبت شيئًا (ابن كثير)، ثم زرع، ثم أعناب.</li>
<li><b>صنوان وغير صنوان:</b> ثلاث نخلات من أصل واحد، ونخلة وحدها (السعدي: «عدة أشجار في أصل واحد»).</li>
<li><b>يسقى بماء واحد:</b> قناة واحدة تمرّ أمام القطع كلها.</li>
<li><b>ونفضل بعضها على بعض في الأكل:</b> تمر أصفر وتمر أحمر، وعنب داكن وعنب فاتح — اختلاف اللون كما عدّه ابن كثير.</li>
</ul>
<div class="grid">
<figure><img src="../elements/design-6/landscapes/sinwan-day.svg" alt=""><figcaption>نهار</figcaption></figure>
<figure><img src="../elements/design-6/landscapes/sinwan-night.svg" alt=""><figcaption>ليل</figcaption></figure>
</div>
<p>ألوانه المقترحة (فُحصت بقواعد التصميم ٣: تباين ٤٫٥ : ١ على الأقل — أقل نسبة {low} — وقواعد الليل الست): الأزرار بلون العنب، النقاط بلون التمر الأحمر، الصلاة بخضرة النخل.</p>

<h2>في الرئيسية</h2>
<div class="grid">{heroes}</div>
</main></body></html>
"""

HERO = """<section class="hero" style="{vars}"><img src="../elements/design-6/landscapes/{id}-{mode}.svg" alt="">
<div class="b"><small>تابع القراءة</small><h3>سورة البقرة · الآية ٢٥٣</h3><span class="btn p">متابعة</span><span class="btn o">استماع</span>
<div class="sw">{sw}</div><small>{label}</small></div></section>"""


def main():
    os.makedirs(OUT, exist_ok=True)
    sizes = []
    for name, paint in (("jannatan", paint_jannatan), ("sinwan", paint_sinwan)):
        for mode in ("day", "night"):
            svg = paint(mode)
            if len(svg.encode()) > MAX_BYTES:
                sys.exit("%s-%s is %d bytes (more than %d)" % (name, mode, len(svg.encode()), MAX_BYTES))
            if "<polyline" in svg or "<line " in svg:
                sys.exit("straight crossing lines are not used")
            with open(os.path.join(OUT, "%s-%s.svg" % (name, mode)), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(svg)
            sizes.append("%s-%s %d KB" % (name, mode, round(len(svg.encode()) / 1024)))
    low, bad = check_palette()
    if bad:
        sys.exit("the Sinwan palette fails: " + "; ".join(bad))
    lowest = min(v[0] for v in low.values())
    # the ayahs are copied from the Tanzil file, never typed
    tanzil = {}
    with open(os.path.join(PROTO, "assets", "tanzil", "quran-uthmani.txt"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("|", 2)
            if len(parts) == 3:
                tanzil[parts[0] + ":" + parts[1]] = parts[2]
    for key in ("13:4", "55:62", "55:64", "55:66", "55:68"):
        if key not in tanzil:
            sys.exit(key + " not found in the Tanzil file")
    ayah = tanzil["13:4"]
    jannatan_ayat = " ".join("%s ﴿%s﴾" % (tanzil["55:" + a], "".join("٠١٢٣٤٥٦٧٨٩"[int(ch)] for ch in a))
                             for a in ("62", "64", "66", "68"))
    jt = P3.DIRECTIONS["jannatan"]
    heroes = []
    for tid, tokens in (("jannatan", jt), ("sinwan", SINWAN_TOKENS)):
        for mode, theme in (("day", "light"), ("night", "dark")):
            c = tokens[theme]
            heroes.append(HERO.format(
                vars=";".join("--%s:%s" % (k, v) for k, v in c.items()) + ";background:" + c["bg"],
                id=tid, mode=mode, sw="".join("<i style='background:%s'></i>" % c[r]
                                               for r in ("primary", "dot", "second", "card")),
                label=("الجنّتان" if tid == "jannatan" else "صِنوان") + (" — نهار" if mode == "day" else " — ليل")))
    page = (SAMPLES.replace("{sizes}", "، ".join(sizes)).replace("{ayah}", ayah).replace("{jannatan_ayat}", jannatan_ayat)
            .replace("{low}", ("%.2f" % lowest).replace(".", "٫") + " : ١").replace("{heroes}", "".join(heroes)))
    with open(os.path.join(PROTO, "round-6-samples.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("Wrote", ", ".join(sizes), "and round-6-samples.html; Sinwan palette lowest %.2f : 1" % lowest)


if __name__ == "__main__":
    main()
