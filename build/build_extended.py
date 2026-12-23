"""Frimet extended: original Hebrew skeletons (build_original.py, from
design/hebrew-fonts in mazati-next) + new Latin skeletons drawn with the same
broad-nib sweep, in two weights.

Bold    = the original nib (the weight the site uses today).
Regular = same skeletons, nib scaled to 60% (systematic thinning, not faux).

Outputs to ../dist: Frimet-Bold.ttf/.woff2, Frimet-Regular.ttf/.woff2
License: free with credit (see ../LICENSE.md).
Run: ../venv/bin/python build_extended.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_original as orig
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

H, ASC, DESC = orig.H, orig.ASC, orig.DESC
DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')
os.makedirs(DIST, exist_ok=True)

def latin_glyphs(st):
    """Original Hebrew/digits/punctuation plus Latin A-Z a-z and extra marks,
    all as skeletons for the same nib sweep."""
    G = orig.glyphs(st)
    nib = st['nib']
    ex = max(x for x, _ in nib); ey = max(y for _, y in nib)
    T, B, A, D = H - ey, ey, ASC - 40 - ey, DESC + ey
    h = lambda f: B + (T - B) * f
    X = h(.74)                       # x-height skeleton top
    xd = lambda f: B + (X - B) * f   # fraction of x-height
    Yd = B - (T - B) * .38           # descender skeleton bottom
    def add(ch, w, fn, scale=True):
        w = w * (st['wide'] if scale else 1); L, R = ex, w - ex
        x = lambda f: L + (R - L) * f
        G[ch] = (w, [orig.path(p, st) for p in fn(L, R, x)])

    # ---- uppercase (cap height = Hebrew height) ----
    add('A', 600, lambda L,R,x: [[(L,B),(x(.5),T),(R,B)], [(x(.23),h(.32)),(x(.77),h(.32))]])
    add('B', 630, lambda L,R,x: [[(L,T),(L,B)],
        [(L,T),(x(.66),T,160),(R,h(.75),160),(x(.66),h(.52)),(L,h(.52))],
        [(x(.66),h(.52)),(R,h(.29),170),(x(.66),B,120),(L,B)]])
    add('C', 580, lambda L,R,x: [[(x(.90),h(.83)),(x(.64),T,190),(x(.26),T,190),(L,h(.70),190),
        (L,h(.30),190),(x(.26),B,190),(x(.64),B,190),(x(.90),h(.17))]])
    add('D', 600, lambda L,R,x: [[(L,T),(L,B)],
        [(L,T),(x(.52),T,210),(R,h(.68),210),(R,h(.32),210),(x(.52),B,210),(L,B)]])
    add('E', 500, lambda L,R,x: [[(R,T),(L,T),(L,B),(R,B)], [(L,h(.52)),(x(.76),h(.52))]])
    add('F', 480, lambda L,R,x: [[(R,T),(L,T),(L,B)], [(L,h(.52)),(x(.76),h(.52))]])
    add('G', 620, lambda L,R,x: [[(x(.92),h(.83)),(x(.64),T,190),(x(.26),T,190),(L,h(.70),190),
        (L,h(.30),190),(x(.26),B,190),(x(.68),B,190),(R,h(.22),150),(R,h(.44))],
        [(x(.56),h(.44)),(R,h(.44))]])
    add('H', 600, lambda L,R,x: [[(L,T),(L,B)], [(R,T),(R,B)], [(L,h(.52)),(R,h(.52))]])
    add('I', 300, lambda L,R,x: [[(x(.5),T),(x(.5),B)], [(L,T),(R,T)], [(L,B),(R,B)]])
    add('J', 460, lambda L,R,x: [[(R,T),(R,h(.24),200),(x(.52),B,200),(L,h(.16))]])
    add('K', 580, lambda L,R,x: [[(L,T),(L,B)], [(R,T),(L,h(.40))], [(x(.36),h(.57)),(R,B)]])
    add('L', 480, lambda L,R,x: [[(L,T),(L,B),(R,B)]])
    add('M', 780, lambda L,R,x: [[(L,B),(L,T),(x(.5),h(.36)),(R,T),(R,B)]])
    add('N', 620, lambda L,R,x: [[(L,B),(L,T),(R,B),(R,T)]])
    add('O', 640, lambda L,R,x: [[(x(.5),T),(x(.82),T,210),(R,h(.68),210),(R,h(.32),210),
        (x(.82),B,210),(x(.18),B,210),(L,h(.32),210),(L,h(.68),210),(x(.18),T,210),(x(.5),T)]])
    add('P', 620, lambda L,R,x: [[(L,B),(L,T)],
        [(L,T),(x(.68),T,190),(R,h(.72),190),(x(.68),h(.47)),(L,h(.47))]])
    add('Q', 640, lambda L,R,x: [[(x(.5),T),(x(.82),T,210),(R,h(.68),210),(R,h(.32),210),
        (x(.82),B,210),(x(.18),B,210),(L,h(.32),210),(L,h(.68),210),(x(.18),T,210),(x(.5),T)],
        [(x(.60),h(.28)),(x(.98),B-80)]])
    add('R', 640, lambda L,R,x: [[(L,B),(L,T)],
        [(L,T),(x(.68),T,190),(R,h(.72),190),(x(.68),h(.47)),(L,h(.47))],
        [(x(.52),h(.47)),(R,B)]])
    add('S', 540, lambda L,R,x: [[(x(.88),h(.85)),(x(.60),T,180),(x(.24),T,180),(L,h(.73),170),
        (x(.30),h(.55),160),(x(.70),h(.45),160),(R,h(.27),170),(x(.76),B,180),(x(.36),B,180),(x(.12),h(.15))]])
    add('T', 540, lambda L,R,x: [[(L,T),(R,T)], [(x(.5),T),(x(.5),B)]])
    add('U', 620, lambda L,R,x: [[(L,T),(L,h(.28),210),(x(.30),B,210),(x(.70),B,210),(R,h(.28),210),(R,T)]])
    add('V', 600, lambda L,R,x: [[(L,T),(x(.5),B),(R,T)]])
    add('W', 840, lambda L,R,x: [[(L,T),(x(.26),B),(x(.5),h(.44)),(x(.74),B),(R,T)]])
    add('X', 580, lambda L,R,x: [[(L,T),(R,B)], [(R,T),(L,B)]])
    add('Y', 580, lambda L,R,x: [[(L,T),(x(.5),h(.46)),(R,T)], [(x(.5),h(.46)),(x(.5),B)]])
    add('Z', 540, lambda L,R,x: [[(L,T),(R,T),(L,B),(R,B)]])

    # ---- lowercase (x-height 70% of cap, ascenders to cap) ----
    add('a', 520, lambda L,R,x: [[(x(.80),xd(.80)),(x(.48),X,160),(x(.16),X,160),(L,xd(.66),160),
        (L,xd(.30),160),(x(.20),B,160),(x(.52),B,160),(x(.80),xd(.24))],
        [(x(.80),X),(x(.80),B)]])
    add('b', 540, lambda L,R,x: [[(L,T),(L,B)],
        [(L,xd(.80)),(x(.52),X,170),(x(.84),X,170),(R,xd(.66),170),(R,xd(.30),170),(x(.52),B,170),(L,B)]])
    add('c', 460, lambda L,R,x: [[(x(.92),xd(.82)),(x(.62),X,170),(x(.26),X,170),(L,xd(.66),170),
        (L,xd(.30),170),(x(.26),B,170),(x(.62),B,170),(x(.92),xd(.18))]])
    add('d', 540, lambda L,R,x: [[(R,T),(R,B)],
        [(R,xd(.80)),(x(.48),X,170),(x(.16),X,170),(L,xd(.66),170),(L,xd(.30),170),(x(.48),B,170),(R,B)]])
    add('e', 570, lambda L,R,x: [[(L,xd(.44)),(x(.94),xd(.44))],
        [(x(.96),xd(.80)),(x(.62),X,170),(x(.24),X,170),(L,xd(.68),170),(L,xd(.28),170),
        (x(.26),B,170),(x(.66),B,170),(x(.96),xd(.16))]])
    add('f', 340, lambda L,R,x: [[(x(.86),T),(x(.50),T,150),(x(.34),h(.80),150),(x(.34),B)],
        [(x(.02),X),(x(.78),X)]])
    add('g', 540, lambda L,R,x: [[(x(.80),xd(.80)),(x(.48),X,160),(x(.16),X,160),(L,xd(.66),160),
        (L,xd(.30),160),(x(.20),B,160),(x(.52),B,160),(x(.80),xd(.24))],
        [(x(.80),X),(x(.80),Yd+90,170),(x(.48),Yd,170),(x(.14),Yd+40)]])
    add('h', 560, lambda L,R,x: [[(L,T),(L,B)],
        [(L,xd(.72)),(x(.44),X,160),(x(.80),X,160),(R,xd(.64),160),(R,B)]])
    add('i', 280, lambda L,R,x: [[(x(.5),X),(x(.5),B)], [(x(.5)-38,h(.90)),(x(.5)+38,h(.90))]])
    add('j', 300, lambda L,R,x: [[(x(.72),X),(x(.72),Yd+90,170),(x(.36),Yd,170),(L,Yd+50)],
        [(x(.72)-38,h(.90)),(x(.72)+38,h(.90))]])
    add('k', 520, lambda L,R,x: [[(L,T),(L,B)], [(R,X),(L,xd(.34))], [(x(.38),xd(.54)),(R,B)]])
    add('l', 280, lambda L,R,x: [[(x(.5),T),(x(.5),B)]])
    add('m', 820, lambda L,R,x: [[(L,B),(L,X)],
        [(L,xd(.72)),(x(.26),X,150),(x(.44),X,150),(x(.5),xd(.64),150),(x(.5),B)],
        [(x(.5),xd(.72)),(x(.68),X,150),(x(.86),X,150),(R,xd(.64),150),(R,B)]])
    add('n', 560, lambda L,R,x: [[(L,B),(L,X)],
        [(L,xd(.72)),(x(.44),X,160),(x(.80),X,160),(R,xd(.64),160),(R,B)]])
    add('o', 540, lambda L,R,x: [[(x(.5),X),(x(.82),X,180),(R,xd(.66),180),(R,xd(.30),180),
        (x(.82),B,180),(x(.18),B,180),(L,xd(.30),180),(L,xd(.66),180),(x(.18),X,180),(x(.5),X)]])
    add('p', 540, lambda L,R,x: [[(L,X),(L,Yd)],
        [(L,xd(.80)),(x(.52),X,170),(x(.84),X,170),(R,xd(.66),170),(R,xd(.30),170),(x(.52),B,170),(L,B)]])
    add('q', 540, lambda L,R,x: [[(R,X),(R,Yd)],
        [(R,xd(.80)),(x(.48),X,170),(x(.16),X,170),(L,xd(.66),170),(L,xd(.30),170),(x(.48),B,170),(R,B)]])
    add('r', 400, lambda L,R,x: [[(L,B),(L,X)],
        [(L,xd(.70)),(x(.52),X,150),(x(.86),X,150),(R,xd(.76))]])
    add('s', 560, lambda L,R,x: [[(x(.94),xd(.86)),(x(.62),X,170),(x(.24),X,170),(L,xd(.74),160),
        (x(.36),xd(.52),150),(x(.64),xd(.42),150),(R,xd(.24),160),(x(.76),B,170),(x(.34),B,170),(x(.08),xd(.14))]])
    add('t', 380, lambda L,R,x: [[(x(.5),h(.92)),(x(.5),xd(.18),150),(x(.84),B)],
        [(x(.04),X),(x(.96),X)]])
    add('u', 560, lambda L,R,x: [[(L,X),(L,xd(.28),180),(x(.30),B,180),(x(.68),B,180),(x(.80),xd(.26))],
        [(x(.80),X),(x(.80),B)]])
    add('v', 520, lambda L,R,x: [[(L,X),(x(.5),B),(R,X)]])
    add('w', 760, lambda L,R,x: [[(L,X),(x(.26),B),(x(.5),xd(.46)),(x(.74),B),(R,X)]])
    add('x', 500, lambda L,R,x: [[(L,X),(R,B)], [(R,X),(L,B)]])
    add('y', 520, lambda L,R,x: [[(L,X),(x(.5),xd(.30)),(R,X)], [(x(.5),xd(.30)),(x(.34),Yd)]])
    add('z', 460, lambda L,R,x: [[(L,X),(R,X),(L,B),(R,B)]])

    # ---- extra marks useful for publishing ----
    dd = st.get('dot', 1); dw = 2 * ex + dd
    add(';', dw + 30, lambda L,R,x: [[(R,h(.52)),(L,h(.52)-95)], [(L,h(.72)),(R,h(.72))]], False)
    add('&', 620, lambda L,R,x: [[(x(.82),B),(x(.30),h(.52)),(L,h(.78),150),(x(.34),T,150),
        (x(.66),h(.80),140),(x(.30),h(.44)),(x(.78),h(.10),150),(x(.92),B)]])
    add('@', 860, lambda L,R,x: [[(x(.62),h(.30)),(x(.62),h(.68),150),(x(.36),h(.78),150),
        (x(.16),h(.58),150),(x(.16),h(.30),150),(x(.40),h(.18),150),(x(.70),h(.22),150),
        (x(.78),h(.44)),(x(.86),h(.16),190),(x(.60),B,190),(x(.22),B,190),(L,h(.30),190),
        (L,h(.72),190),(x(.30),T,190),(x(.72),T,190),(R,h(.68),190),(R,h(.30))]])
    add('%', 760, lambda L,R,x: [[(x(.28),T),(x(.06),h(.78),130),(x(.06),h(.60),130),(x(.28),h(.48),130),
        (x(.50),h(.60),130),(x(.50),h(.78),130),(x(.28),T)],
        [(x(.78),B),(x(.28),T)],
        [(x(.72),h(.52)),(x(.50),h(.40),130),(x(.50),h(.22),130),(x(.72),h(.10),130),
        (x(.94),h(.22),130),(x(.94),h(.40),130),(x(.72),h(.52))]])
    add('$', 520, lambda L,R,x: [[(x(.88),h(.85)),(x(.60),T,180),(x(.24),T,180),(L,h(.73),170),
        (x(.30),h(.55),160),(x(.70),h(.45),160),(R,h(.27),170),(x(.76),B,180),(x(.36),B,180),(x(.12),h(.15))],
        [(x(.5),A-60),(x(.5),D+90)]])
    add('*', 440, lambda L,R,x: [[(x(.5),h(.92)),(x(.5),h(.48))], [(L,h(.82)),(R,h(.58))],
        [(R,h(.82)),(L,h(.58))]])
    add('=', 480, lambda L,R,x: [[(L,h(.62)),(R,h(.62))], [(L,h(.36)),(R,h(.36))]])
    add('_', 500, lambda L,R,x: [[(L,D+70),(R,D+70)]])
    add('—', 760, lambda L,R,x: [[(L,h(.5)),(R,h(.5))]])
    return G

WEIGHTS = {
    'Bold':    dict(scale=1.00, usWeightClass=700, fsSelection=0x20 | 0x80),
    'Regular': dict(scale=0.60, usWeightClass=400, fsSelection=0x40 | 0x80),
}

def build(style, cfg):
    base = dict(orig.FONTS['Frimet'])
    s = cfg['scale']
    base['nib'] = orig.oval_nib(174 * s, 82 * s, 54, p=6)
    if 'dot' in base:
        base['dot'] = round(base['dot'] * s)
    st = base; sb = st['sb']; nib = st['nib']
    G = latin_glyphs(st)
    order, cmap, gl, hm = ['.notdef', 'space'], {32: 'space', 160: 'space'}, {}, {}
    def draw(shape, dx):
        pen = TTGlyphPen(None)
        for poly in getattr(shape, 'geoms', [shape]):
            if poly.area < 60: continue
            poly = orient(poly, -1)
            for ring in [poly.exterior, *poly.interiors]:
                if abs(Polygon(ring).area) < 60: continue
                pts = [(round(x + dx), round(y)) for x, y in ring.coords[:-1]]
                pts = [p for i, p in enumerate(pts) if p != pts[i - 1]]
                pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()
        return pen.glyph()
    gl['.notdef'] = draw(Polygon([(60,0),(440,0),(440,H),(60,H)],
                                 [[(130,70),(370,70),(370,H-70),(130,H-70)]]), 0)
    gl['space'] = TTGlyphPen(None).glyph()
    hm['.notdef'] = (500, 60); hm['space'] = (round(225 * st['wide']), 0)
    for ch, (w, lines) in G.items():
        # optical thinning: e/s/g counters close up at the Bold nib size
        gs = {'e': .74, 's': .74, 'g': .85}.get(ch, 1) if s == 1 else 1
        nib_g = orig.oval_nib(174 * s * gs, 82 * s * gs, 54, p=6) if gs != 1 else nib
        shape = unary_union([orig.sweep(l, nib_g) for l in lines]).simplify(.6)
        x0, _, x1, _ = shape.bounds; g = 'uni%04X' % ord(ch)
        order.append(g); cmap[ord(ch)] = g
        gl[g] = draw(shape, sb - x0); hm[g] = (round(x1 - x0 + 2 * sb), sb)
    for a, b in ((0x5F3, 0x27), (0x5F3, 0x2019), (0x5F4, 0x22), (0x5F4, 0x201D),
                 (0x2014, 0x2013)):
        if a in cmap: cmap[b] = cmap[a]
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(gl)
    fb.setupHorizontalMetrics({g: (hm[g][0],
        fb.font['glyf'][g].xMin if fb.font['glyf'][g].numberOfContours else 0)
        for g in order})
    fb.setupHorizontalHeader(ascent=930, descent=-250, lineGap=0)
    ey = max(y for _, y in nib)
    xheight = round((ey + (H - 2 * ey) * .74) + ey)
    fb.setupNameTable({
        'familyName': 'Frimet', 'styleName': style,
        'uniqueFontIdentifier': f'Frimet {style} 1.100',
        'fullName': f'Frimet {style}', 'psName': f'Frimet-{style}',
        'version': 'Version 1.100',
        'copyright': 'Copyright 2026 Gilad Frimet / Frimet Design',
        'manufacturer': 'Frimet Design', 'designer': 'Gilad Frimet',
        'description': 'Frimet: an original Hebrew and Latin display typeface '
                       'drawn with a virtual broad nib, made for mazati.co.il '
                       'so headlines do not look like a generic AI template.',
        'sampleText': 'מצאתי לי Frimet AaBbGg 0123456789',
        'licenseDescription': 'Free with credit: free for personal and '
                              'commercial use with credit to Gilad Frimet / '
                              'Frimet Design. Do not sell the font itself. '
                              'Full license: https://github.com/frimet2000/frimet-font',
        'licenseURL': 'https://github.com/frimet2000/frimet-font/blob/main/LICENSE.md',
        'typographicFamily': 'Frimet', 'typographicSubfamily': style,
    })
    fb.setupOS2(version=4, sTypoAscender=930, sTypoDescender=-250, sTypoLineGap=0,
                usWinAscent=930, usWinDescent=260, sCapHeight=H, sxHeight=xheight,
                fsSelection=cfg['fsSelection'], usWeightClass=cfg['usWeightClass'],
                usWidthClass=6, fsType=4,
                ulUnicodeRange1=(1 << 0) | (1 << 1) | (1 << 11), achVendID='MZTI')
    fb.setupPost()
    fb.font['head'].macStyle = 1 if style == 'Bold' else 0
    ttf = os.path.join(DIST, f'Frimet-{style}.ttf')
    fb.font.save(ttf)
    fb.font.flavor = 'woff2'
    woff2 = os.path.join(DIST, f'Frimet-{style}.woff2')
    fb.font.save(woff2)
    print(style, len(cmap), 'chars', len(order), 'glyphs',
          os.path.getsize(ttf), 'ttf', os.path.getsize(woff2), 'woff2')

if __name__ == '__main__':
    for style, cfg in WEIGHTS.items():
        build(style, cfg)
