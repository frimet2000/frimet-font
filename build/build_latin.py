"""Frimet Latin 1.2: redraws A-Z a-z (and @ & $ % *) for both weights.

The Latin letters are still hand-written skeletons swept by a virtual broad pen, but the pen is held
at 30 degrees, the Latin angle, where the Hebrew pen is held at 54. That keeps stems as heavy as the
Hebrew ones while the horizontals get lighter, so a, e, g and s stay open.
Hebrew, digits and the other marks are copied from the input fonts unchanged.

usage: python build_latin.py <dir with Frimet-Bold.ttf and Frimet-Regular.ttf> <output dir>
"""
import math
import sys
from pathlib import Path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from shapely.geometry import LineString, MultiPoint, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

H, XH, ASC, DESC = 640, 512, 800, -190
WEIGHTS = {"Bold": (155, 70), "Regular": (90, 42)}
LIGHTER = {"e": .90, "a": .90, "g": .92, "s": .92, "B": .96, "@": .62, "&": .88, "$": .86, "%": .62, "*": .62}


def nib(a, b, deg=30, n=48, p=5):
    t, out = math.radians(deg), []
    for i in range(n):
        u = 2 * math.pi * i / n
        c, s = math.cos(u), math.sin(u)
        x = a / 2 * math.copysign(abs(c) ** (2 / p), c)
        y = b / 2 * math.copysign(abs(s) ** (2 / p), s)
        out.append((x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)))
    return out


def curve(pts):
    """Polyline whose points may carry a corner radius; a corner may use the whole of an end segment."""
    out = [pts[0][:2]]
    rad = lambda i: pts[i][2] if len(pts[i]) > 2 else 0
    for i in range(1, len(pts) - 1):
        p, r = pts[i], rad(i)
        if not r:
            out.append(p[:2])
            continue
        ends = []
        for j in (i - 1, i + 1):
            q = pts[j]
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            t = min(r, d * (.5 if 0 < j < len(pts) - 1 and rad(j) else 1)) / d
            ends.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
        a, b = ends
        k = .60
        c1 = [a[m] + (p[m] - a[m]) * k for m in (0, 1)]
        c2 = [b[m] + (p[m] - b[m]) * k for m in (0, 1)]
        for s in range(25):
            t = s / 24
            u = 1 - t
            out.append(tuple(u ** 3 * a[m] + 3 * u * u * t * c1[m] + 3 * u * t * t * c2[m] + t ** 3 * b[m] for m in (0, 1)))
    out.append(pts[-1][:2])
    return out


def sweep(line, pen):
    return unary_union([MultiPoint([(x + a, y + b) for x, y in seg for a, b in pen]).convex_hull
                        for seg in zip(line, line[1:]) if seg[0] != seg[1]])


def skeletons(ch, ex, ey, bold):
    """Skeleton strokes of one letter. Widths are the outer widths of the Bold."""
    T, B, X, A, D = H - ey, ey, XH - ey, ASC - ey, DESC + ey
    c = lambda f: B + (T - B) * f
    v = lambda f: B + (X - B) * f

    def go(w, fn):
        w = w if bold else w * .93
        L, R = ex, w - ex
        return fn(L, R, lambda f: L + (R - L) * f)

    ring = lambda L, R, lo, hi, r: [((L + R) / 2, hi), (R, hi, r), (R, lo, r), (L, lo, r), (L, hi, r), ((L + R) / 2, hi)]
    G = {
        # capitals
        "A": (640, lambda L, R, x: [[(L, B), (x(.5), T), (R, B)], [(x(.2), c(.27)), (x(.8), c(.27))]]),
        "B": (590, lambda L, R, x: [[(L, T), (L, B)], [(L, T), (x(.92), T, 150), (x(.92), c(.52), 150), (L, c(.52))],
                                    [(L, c(.52)), (R, c(.52), 170), (R, B, 170), (L, B)]]),
        "C": (600, lambda L, R, x: [[(R, c(.80)), (x(.86), T, 110), (L, T, 260), (L, B, 260), (x(.86), B, 110), (R, c(.20))]]),
        "D": (640, lambda L, R, x: [[(L, T), (L, B)], [(L, T), (R, T, 270), (R, B, 270), (L, B)]]),
        "E": (510, lambda L, R, x: [[(R, T), (L, T), (L, B), (R, B)], [(L, c(.51)), (x(.86), c(.51))]]),
        "F": (490, lambda L, R, x: [[(R, T), (L, T), (L, B)], [(L, c(.47)), (x(.88), c(.47))]]),
        "G": (650, lambda L, R, x: [[(x(.96), c(.82)), (x(.82), T, 110), (L, T, 260), (L, B, 260), (R, B, 190), (R, c(.45)), (x(.58), c(.45))]]),
        "H": (630, lambda L, R, x: [[(L, T), (L, B)], [(R, T), (R, B)], [(L, c(.5)), (R, c(.5))]]),
        "I": (2 * ex, lambda L, R, x: [[(ex, T), (ex, B)]]),
        "J": (450, lambda L, R, x: [[(R, T), (R, B, 210), (x(.12), B, 90), (L, c(.20))]]),
        "K": (620, lambda L, R, x: [[(L, T), (L, B)], [(R, T), (L, c(.36))], [(x(.36), c(.58)), (R, B)]]),
        "L": (480, lambda L, R, x: [[(L, T), (L, B), (R, B)]]),
        "M": (790, lambda L, R, x: [[(L, B), (L, T), (x(.5), c(.24)), (R, T), (R, B)]]),
        "N": (650, lambda L, R, x: [[(L, B), (L, T), (R, B), (R, T)]]),
        "O": (690, lambda L, R, x: [ring(L, R, B, T, 270)]),
        "P": (580, lambda L, R, x: [[(L, B), (L, T)], [(L, T), (R, T, 200), (R, c(.38), 200), (L, c(.38))]]),
        "Q": (690, lambda L, R, x: [ring(L, R, B, T, 270), [(x(.60), c(.28)), (x(1.02), B - 70)]]),
        "R": (620, lambda L, R, x: [[(L, B), (L, T)], [(L, T), (x(.95), T, 200), (x(.95), c(.42), 200), (L, c(.42))], [(x(.48), c(.42)), (R, B)]]),
        "S": (560, lambda L, R, x: [[(x(.95), c(.82)), (x(.80), T, 110), (L, T, 175), (L, c(.60), 150), (R, c(.42), 150), (R, B, 175), (x(.18), B, 110), (L, c(.18))]]),
        "T": (570, lambda L, R, x: [[(L, T), (R, T)], [(x(.5), T), (x(.5), B)]]),
        "U": (640, lambda L, R, x: [[(L, T), (L, B, 240), (R, B, 240), (R, T)]]),
        "V": (640, lambda L, R, x: [[(L, T), (x(.5), B), (R, T)]]),
        "W": (930, lambda L, R, x: [[(L, T), (x(.26), B), (x(.5), c(.86)), (x(.74), B), (R, T)]]),
        "X": (620, lambda L, R, x: [[(L, T), (R, B)], [(R, T), (L, B)]]),
        "Y": (620, lambda L, R, x: [[(L, T), (x(.5), c(.42)), (R, T)], [(x(.5), c(.42)), (x(.5), B)]]),
        "Z": (560, lambda L, R, x: [[(L, T), (R, T), (L, B), (R, B)]]),
        # lowercase
        "a": (500, lambda L, R, x: [[(L, v(.88)), (x(.16), X, 80), (R, X, 180), (R, B)], [(R, v(.55)), (L, v(.55), 150), (L, B, 150), (x(.55), B), (R, v(.22))]]),
        "b": (540, lambda L, R, x: [[(L, A), (L, B)], [(L, v(.62)), (x(.38), X, 110), (R, X, 210), (R, B, 210), (L, B)]]),
        "c": (470, lambda L, R, x: [[(R, v(.80)), (x(.85), X, 90), (L, X, 210), (L, B, 210), (x(.85), B, 90), (R, v(.20))]]),
        "d": (540, lambda L, R, x: [[(R, A), (R, B)], [(R, X), (L, X, 210), (L, B, 210), (x(.62), B, 110), (R, v(.38))]]),
        "e": (530, lambda L, R, x: [[(L, v(.50)), (R, v(.50)), (R, X, 200), (L, X, 210), (L, B, 210), (x(.82), B, 110), (x(.97), v(.13))]]),
        "f": (370, lambda L, R, x: [[(R, A), (x(.30), A, 170), (x(.30), B)], [(L - ex * .25, X), (x(.92), X)]]),
        "g": (540, lambda L, R, x: [[(R, X), (L, X, 210), (L, B, 210), (x(.62), B, 110), (R, v(.38))], [(R, X), (R, D, 190), (x(.12), D)]]),
        "h": (530, lambda L, R, x: [[(L, A), (L, B)], [(L, v(.58)), (x(.38), X, 110), (R, X, 200), (R, B)]]),
        "i": (2 * ex, lambda L, R, x: [[(ex, X), (ex, B)]]),
        "j": (2 * ex + 90, lambda L, R, x: [[(R, X), (R, D, 170), (L - 10, D)]]),
        "k": (540, lambda L, R, x: [[(L, A), (L, B)], [(R, X), (L, v(.28))], [(x(.38), v(.55)), (R, B)]]),
        "l": (2 * ex, lambda L, R, x: [[(ex, A), (ex, B)]]),
        "m": (800, lambda L, R, x: [[(L, X), (L, B)], [(L, v(.58)), (x(.18), X, 90), (x(.5), X, 170), (x(.5), B)],
                                    [(x(.5), v(.58)), (x(.68), X, 90), (R, X, 170), (R, B)]]),
        "n": (530, lambda L, R, x: [[(L, X), (L, B)], [(L, v(.58)), (x(.38), X, 110), (R, X, 200), (R, B)]]),
        "o": (550, lambda L, R, x: [ring(L, R, B, X, 215)]),
        "p": (540, lambda L, R, x: [[(L, X), (L, D)], [(L, v(.62)), (x(.38), X, 110), (R, X, 210), (R, B, 210), (L, B)]]),
        "q": (540, lambda L, R, x: [[(R, X), (R, D)], [(R, X), (L, X, 210), (L, B, 210), (x(.62), B, 110), (R, v(.38))]]),
        "r": (380, lambda L, R, x: [[(L, X), (L, B)], [(L, v(.58)), (x(.55), X, 110), (R, X)]]),
        "s": (470, lambda L, R, x: [[(x(.96), v(.88)), (x(.84), X, 60), (L, X, 140), (L, v(.56), 110), (R, v(.44), 110), (R, B, 140), (x(.14), B, 60), (L, v(.12))]]),
        "t": (380, lambda L, R, x: [[(x(.30), T + 20), (x(.30), B, 150), (R, B)], [(L - ex * .25, X), (x(.96), X)]]),
        "u": (530, lambda L, R, x: [[(L, X), (L, B, 200), (x(.62), B, 110), (R, v(.42))], [(R, X), (R, B)]]),
        "v": (540, lambda L, R, x: [[(L, X), (x(.5), B), (R, X)]]),
        "w": (800, lambda L, R, x: [[(L, X), (x(.26), B), (x(.5), v(.90)), (x(.74), B), (R, X)]]),
        "x": (530, lambda L, R, x: [[(L, X), (R, B)], [(R, X), (L, B)]]),
        "y": (540, lambda L, R, x: [[(L, X), (x(.52), B + 10)], [(R, X), (x(.36), D, 60), (x(.08), D)]]),
        "z": (480, lambda L, R, x: [[(L, X), (R, X), (L, B), (R, B)]]),
    }
    G["$"] = (560, lambda L, R, x: G["S"][1](L, R, x) + [[(x(.5), T + 70), (x(.5), T)], [(x(.5), B), (x(.5), B - 70)]])
    G["&"] = (680, lambda L, R, x: [[(R, B), (x(.16), c(.70), 60), (x(.16), T, 120), (x(.66), T, 120), (x(.66), c(.60), 90), (L, c(.42), 120), (L, B, 160), (x(.62), B, 150), (R, c(.44))]])
    G["@"] = (860, lambda L, R, x: [[(x(.66), c(.68)), (x(.30), c(.68), 130), (x(.30), c(.24), 130), (x(.66), c(.24), 60), (x(.68), c(.70))],
                                    [(x(.67), c(.68)), (x(.67), c(.22), 70), (R, c(.22), 130), (R, T, 260), (L, T, 260), (L, B - 60, 260), (x(.80), B - 60)]])
    small = lambda cx, cy, w, t: ring(cx - w, cx + w, cy - t, cy + t, 90)
    G["%"] = (800, lambda L, R, x: [small(L + 105, T - 95, 105, 95), small(R - 105, B + 95, 105, 95), [(x(.74), T), (x(.26), B)]])
    G["*"] = (360, lambda L, R, x: [[((L + R) / 2 + s * 115 * math.cos(math.radians(d)), T - 110 + s * 115 * math.sin(math.radians(d))) for s in (-1, 1)] for d in (90, 30, 150)])
    return go(*G[ch])


def dot(cx, y, size):
    """The i dot: the Hebrew-style slanted lozenge with soft corners."""
    return Polygon([(cx + a, y + b) for a, b in nib(size, size * .80, 30, p=3.4)])


def draw(shape, dx):
    pen = TTGlyphPen(None)
    for poly in getattr(shape, "geoms", [shape]):
        poly = orient(poly, -1)
        for r in [poly.exterior, *poly.interiors]:
            if abs(Polygon(r).area) < 120:
                continue
            pts = [(round(x + dx), round(y)) for x, y in r.coords[:-1]]
            pts = [p for i, p in enumerate(pts) if p != pts[i - 1]]
            pen.moveTo(pts[0])
            for p in pts[1:]:
                pen.lineTo(p)
            pen.closePath()
    return pen.glyph()


STEP = 16


def profile(shape, w):
    """Free space at the left and right of a glyph, per horizontal band."""
    left, right = {}, {}
    for y in range(-12 * STEP, ASC, STEP):
        cut = shape.intersection(box(-400, y, 2000, y + STEP))
        if not cut.is_empty:
            left[y], right[y] = cut.bounds[0], w - cut.bounds[2]
    return left, right


def gap(a, b, cap):
    """Mean visible white between two letters inside the zone they share, and the closest distance."""
    zone = [y for y in range(0, XH, STEP)]
    d = [min(a.get(y, cap), cap) + min(b.get(y, cap), cap) for y in zone]
    close = [a[y] + b[y] for y in a if y in b]
    return sum(d) / len(d), min(close) if close else 999


def build(src, out, style):
    f = TTFont(src / f"Frimet-{style}.ttf")
    a, b = WEIGHTS[style]
    bold = style == "Bold"
    side = 38 if bold else 48
    glyf, hmtx, cmap = f["glyf"], f["hmtx"], f.getBestCmap()
    info = {}
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz$&@%*":
        k = LIGHTER.get(ch, 1) if bold else (.8 if ch in "@%*" else 1)
        pen = nib(a * k, b * k)
        ex, ey = max(x for x, _ in pen), max(y for _, y in pen)
        parts = [sweep(curve(s), pen) for s in skeletons(ch, ex, ey, bold)]
        if ch in "ij":
            size = 176 if bold else 112
            cx = ex if ch == "i" else ex + 90
            parts.append(dot(cx, XH + (52 if bold else 74) + size * .43, size))
        shape = unary_union(parts).buffer(3).buffer(-6).buffer(3).simplify(.35)
        x0, _, x1, _ = shape.bounds
        # round sides sit closer than straight ones
        lsb = side - (12 if ch in "CGOQcdegoq@" else 24 if ch in "AVWXYTvwxy" else 0) + (0 if ch not in "ftj" else -14)
        rsb = side - (12 if ch in "DOQbeops@" else 24 if ch in "AVWXYTvwxykKrf" else 0)
        g, width = cmap[ord(ch)], round(x1 - x0 + lsb + rsb)
        glyf[g] = draw(shape, lsb - x0)
        glyf[g].recalcBounds(glyf)
        hmtx[g] = (width, glyf[g].xMin)
        from shapely.affinity import translate
        info[ch] = (g, profile(translate(shape, lsb - x0), width))
    letters = [c for c in info if c.isalpha()]
    cap, target = (120, None) if bold else (130, None)
    ref = [gap(info[p][1][1], info[q][1][0], cap)[0] for p, q in ("nn", "HH", "no", "oo", "nu")]
    target = sum(ref) / len(ref)
    rules = []
    for p in letters:
        for q in letters:
            if p.islower() and q.isupper():
                continue
            mean, close = gap(info[p][1][1], info[q][1][0], cap)
            k = (target - mean) * .8
            k = max(min(k, 14), -95, (40 if bold else 42) - close)
            if abs(k) >= 7:
                rules.append(f"pos {info[p][0]} {info[q][0]} {round(k)};")
    for p in "TVWYFPLrvwy":                     # punctuation tucks under open letters
        for q in ".,":
            if p != "L":
                rules.append(f"pos {info[p][0]} {cmap[ord(q)]} {-70 if p in 'TVWYFP' else -40};")
    addOpenTypeFeaturesFromString(f, "languagesystem DFLT dflt; languagesystem latn dflt;\nfeature kern {\nlookup k {\n" + "\n".join(rules) + "\n} k;\n} kern;")
    f["OS/2"].sxHeight = XH
    f["hhea"].advanceWidthMax = max(w for w, _ in hmtx.metrics.values())
    for r in f["name"].names:
        if r.nameID in (3, 5):
            r.string = str(r).replace("1.100", "1.200")
    f["head"].fontRevision = 1.2
    for flavor, ext in ((None, "ttf"), ("woff2", "woff2")):
        f.flavor = flavor
        f.save(out / f"Frimet-{style}.{ext}")
    print(style, "kerning pairs", len(rules), "space target", round(target))


if __name__ == "__main__":
    source, output = Path(sys.argv[1]), Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    for s in sys.argv[3:] or WEIGHTS:
        build(source, output, s)
