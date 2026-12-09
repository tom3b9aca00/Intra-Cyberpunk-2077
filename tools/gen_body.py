"""Hologramme « scan 3D » du corps pour l'écran Cyberware (Ripperdoc).

Le SVG produit est collé dans le script (constante CW_BODY).
Contrat avec le script :
  - classes animées : cw-floor cw-aura cw-tilt cw-skin cw-mesh cw-organs cw-lungs
    cw-bones cw-nerves cw-vessels cw-brain cw-eyes cw-chip cw-heart cw-node
    cw-contour cw-scan cw-scanband
  - zones de surbrillance : .cw-zone[data-zone=...]
  - zones survolables : [data-hit=...]
  ids : cortex face os arms hands skeleton nervous circ integ legs

Usage : python3 tools/gen_body.py sortie.svg
"""
import math
import sys

RED, HOT, CYAN, YEL = '#ff5a5a', '#ff2e3f', '#5ef6ff', '#f5c842'
BONE = '#f4fbff'

# ---------------------------------------------------------------- silhouette
# Moitié droite (à l'écran), du haut du crâne jusqu'à l'entrejambe.
RIGHT = [
    (150, 18), (163, 20), (172, 28), (177, 42), (178, 56), (181, 58), (183, 66), (181, 76),
    (177, 79), (174, 88), (167, 97), (162, 104), (162, 114), (170, 121), (186, 126),
    (203, 131), (216, 138), (224, 150), (227, 166), (231, 188), (237, 210), (243, 229),
    (251, 250), (258, 272), (264, 292), (268, 303), (275, 311), (281, 325), (284, 341),
    (284, 355), (280, 366), (273, 371), (266, 369), (261, 360), (258, 347),
    (253, 339), (246, 333), (244, 325), (249, 319), (254, 306), (249, 286),
    (241, 264), (233, 246), (226, 229), (219, 208), (213, 190), (205, 178), (202, 190),
    (198, 208), (192, 228), (186, 250), (184, 267), (188, 285), (194, 305), (197, 326),
    (198, 352), (196, 382), (192, 410), (188, 436), (187, 452), (192, 474), (193, 497),
    (188, 522), (182, 548), (180, 560), (186, 569), (194, 578), (192, 586), (176, 588),
    (166, 585), (166, 571), (166, 556), (164, 528), (164, 500), (163, 474), (162, 452),
    (162, 436), (161, 410), (160, 380), (158, 356), (154, 345), (150, 342),
]
LEFT = [(300 - x, y) for x, y in reversed(RIGHT[1:-1])]
OUTLINE = RIGHT + LEFT
TENSION = 0.45


def _ctrl(pts, i):
    n = len(pts)
    p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
    c1 = (p1[0] + (p2[0] - p0[0]) * TENSION / 3, p1[1] + (p2[1] - p0[1]) * TENSION / 3)
    c2 = (p2[0] - (p3[0] - p1[0]) * TENSION / 3, p2[1] - (p3[1] - p1[1]) * TENSION / 3)
    return p1, c1, c2, p2


def smooth_closed(pts):
    d = f'M{pts[0][0]},{pts[0][1]}'
    for i in range(len(pts)):
        _, c1, c2, p2 = _ctrl(pts, i)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]},{p2[1]}'
    return d + ' Z'


def flatten(pts, steps=14):
    """Échantillonne la courbe lissée -> polygone dense (pour les tranches)."""
    poly = []
    for i in range(len(pts)):
        p1, c1, c2, p2 = _ctrl(pts, i)
        for k in range(steps):
            t = k / steps
            mt = 1 - t
            x = mt**3 * p1[0] + 3 * mt * mt * t * c1[0] + 3 * mt * t * t * c2[0] + t**3 * p2[0]
            y = mt**3 * p1[1] + 3 * mt * mt * t * c1[1] + 3 * mt * t * t * c2[1] + t**3 * p2[1]
            poly.append((x, y))
    return poly


BODY = smooth_closed(OUTLINE)
POLY = flatten(OUTLINE)


def slice_at(y):
    """Segments [x1, x2] de la silhouette à la hauteur y."""
    xs = []
    n = len(POLY)
    for i in range(n):
        (x1, y1), (x2, y2) = POLY[i], POLY[(i + 1) % n]
        if (y1 <= y < y2) or (y2 <= y < y1):
            xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
    xs.sort()
    return [(xs[i], xs[i + 1]) for i in range(0, len(xs) - 1, 2) if xs[i + 1] - xs[i] > 1.5]


def sx(x, s):
    return 150 + (x - 150) * s


def mirror(fn):
    return fn(1) + fn(-1)


o = []
w = o.append

# ================================================================ defs
w('<svg class="cw-body" viewBox="0 0 300 600" aria-hidden="true">')
w(f'''<defs>
  <linearGradient id="cw-skin" x1="0" y1="0" x2="0" y2="600" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#ff8a90"/><stop offset=".3" stop-color="#e2505e"/>
    <stop offset=".52" stop-color="#a24a64"/><stop offset=".7" stop-color="#5d6488"/><stop offset="1" stop-color="#6f97b8"/>
  </linearGradient>
  <linearGradient id="cw-band" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="1"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="cw-core" cx=".5" cy=".3" r=".6">
    <stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="cw-bonefill" cx=".5" cy=".5" r=".6">
    <stop offset="0" stop-color="{BONE}" stop-opacity=".35"/><stop offset="1" stop-color="{BONE}" stop-opacity=".08"/>
  </radialGradient>
  <filter id="cw-blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>
  <filter id="cw-soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="cw-rim" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3.5"/></filter>
  <filter id="cw-glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="cw-clip"><path d="{BODY}"/></clipPath>
  <mask id="cw-scanmask" maskUnits="userSpaceOnUse" x="0" y="0" width="300" height="600">
    <rect class="cw-scanband" x="0" y="0" width="300" height="70" fill="url(#cw-band)"/>
  </mask>
</defs>''')

w(f'<ellipse class="cw-floor" cx="150" cy="590" rx="95" ry="10" fill="{RED}" opacity=".3" filter="url(#cw-blur)"/>')
w(f'<path class="cw-aura" d="{BODY}" fill="{RED}" filter="url(#cw-blur)" opacity=".3"/>')

w('<g class="cw-tilt">')

# ================================================================ peau (verre, plus transparente)
w('<g class="cw-skin" clip-path="url(#cw-clip)">')
w(f'<path d="{BODY}" fill="url(#cw-skin)" opacity=".42"/>')
w('<rect width="300" height="600" fill="url(#cw-core)"/>')
w('<g fill="#3a0c18" opacity=".3" filter="url(#cw-soft)">')
w(mirror(lambda s: f'<ellipse cx="{sx(176,s)}" cy="178" rx="20" ry="5"/>'))
w(mirror(lambda s: f'<ellipse cx="{sx(206,s)}" cy="200" rx="5" ry="22"/>'))
w(mirror(lambda s: f'<ellipse cx="{sx(175,s)}" cy="446" rx="9" ry="6"/>'))
w('</g>')
w('<g fill="#fff" opacity=".16" filter="url(#cw-soft)">')
w('<ellipse cx="146" cy="38" rx="12" ry="9"/>')
w(mirror(lambda s: f'<ellipse cx="{sx(174,s)}" cy="152" rx="16" ry="12"/>'))
w(mirror(lambda s: f'<ellipse cx="{sx(216,s)}" cy="148" rx="8" ry="11"/>'))
w(mirror(lambda s: f'<ellipse cx="{sx(180,s)}" cy="380" rx="10" ry="30"/>'))
w(mirror(lambda s: f'<ellipse cx="{sx(182,s)}" cy="490" rx="7" ry="20"/>'))
w('</g>')
w(f'<path d="{BODY}" fill="none" stroke="#ffd9dc" stroke-width="9" opacity=".5" filter="url(#cw-rim)"/>')
w('</g>')

# ================================================================ zones de surbrillance
ZONES = {
    'cortex': '<ellipse cx="150" cy="44" rx="30" ry="28"/>',
    'face': '<rect x="118" y="56" width="64" height="48"/>',
    'os': '<rect x="134" y="98" width="32" height="26"/>',
    'arms': '<polygon points="196,124 232,128 276,304 244,312 200,190"/><polygon points="104,124 68,128 24,304 56,312 100,190"/>',
    'hands': '<rect x="240" y="300" width="50" height="70"/><rect x="10" y="300" width="50" height="70"/>',
    'legs': '<rect x="100" y="328" width="100" height="270"/>',
}
w('<g clip-path="url(#cw-clip)">')
for z, shape in ZONES.items():
    w(f'<g class="cw-zone" data-zone="{z}" fill="{CYAN}" opacity="0">{shape}</g>')
w('</g>')

# ================================================================ maillage 3D (tranches + méridiens)
mesh = []
# tranches horizontales courbées (face avant) + arrière en pointillé léger
for y in range(22, 588, 6):
    for x1, x2 in slice_at(y):
        wd = x2 - x1
        c = wd * 0.16
        mesh.append(f'<path d="M{x1:.1f},{y} Q{(x1+x2)/2:.1f},{y + c:.1f} {x2:.1f},{y}"/>')
# méridiens (répartis en cosinus : plus serrés vers les bords = volume)
FRACS = (0.12, 0.3, 0.5, 0.7, 0.88)
for t in FRACS:
    k = (1 - math.cos(math.pi * t)) / 2
    lines = {}
    prev_count = None
    for y in range(20, 590, 3):
        segs = slice_at(y)
        if len(segs) != prev_count:
            for key in list(lines):
                if len(lines[key]) > 2:
                    mesh.append('<polyline points="' + ' '.join(f'{px:.1f},{py}' for px, py in lines[key]) + '"/>')
            lines = {}
            prev_count = len(segs)
        for idx, (x1, x2) in enumerate(segs):
            lines.setdefault(idx, []).append((x1 + (x2 - x1) * k, y))
    for pts in lines.values():
        if len(pts) > 2:
            mesh.append('<polyline points="' + ' '.join(f'{px:.1f},{py}' for px, py in pts) + '"/>')

w('<g class="cw-mesh" fill="none" stroke="#ffe6e6" stroke-width=".5" opacity=".35">')
w('<g id="cw-meshlines">' + ''.join(mesh) + '</g>')
w('</g>')

# ================================================================ organes
w('<g class="cw-organs" data-part="circ">')
# poumons
w('<g class="cw-lungs" fill="#ff9aa3" opacity=".28" stroke="#ffc4ca" stroke-width=".6">')
w('<path d="M156,130 C182,124 194,150 193,188 C192,212 174,214 160,206 C156,186 156,158 156,130 Z"/>')
w('<path d="M144,130 C118,124 106,150 107,188 C108,212 124,214 138,206 C140,196 136,188 142,180 C146,160 144,146 144,130 Z"/>')
w('</g>')
# diaphragme
w('<path d="M110,212 Q150,196 190,212" fill="none" stroke="#ffb3bb" stroke-width=".8" opacity=".5"/>')
# foie (côté gauche de l'écran = droit du corps), estomac
w('<path d="M114,214 C124,204 160,206 166,214 C162,230 138,238 118,232 Z" fill="#b8404e" opacity=".5"/>')
w('<path d="M164,214 C184,208 190,230 178,242 C168,250 156,246 158,236 C160,228 164,222 164,214 Z" fill="#e88c8c" opacity=".45"/>')
# reins (en arrière)
w(mirror(lambda s: f'<ellipse cx="{sx(166,s)}" cy="240" rx="6" ry="10" fill="#c0505c" opacity=".35"/>'))
# gros intestin (cadre) + intestin grêle (méandres)
w('<path d="M128,292 V250 Q128,244 134,244 H166 Q172,244 172,250 V292" fill="none" stroke="#e0a080" stroke-width="5" opacity=".38" stroke-linecap="round"/>')
mean = 'M136,254'
for i, y in enumerate(range(254, 292, 7)):
    mean += f' Q{"164" if i % 2 == 0 else "136"},{y + 3.5} {"136" if i % 2 == 0 else "164"},{y + 7}' if False else ''
pts = []
for i, y in enumerate(range(252, 292, 6)):
    x_from, x_to = (136, 164) if i % 2 == 0 else (164, 136)
    pts.append(f'M{x_from},{y} C{x_from},{y - 4} {x_to},{y - 4} {x_to},{y} C{x_to},{y + 3} {x_to},{y + 3} {x_to},{y + 6}')
w(f'<path d="{" ".join(pts)}" fill="none" stroke="#f0b0a0" stroke-width="2.4" opacity=".4"/>')
# vessie
w('<ellipse cx="150" cy="316" rx="9" ry="6" fill="#e8c070" opacity=".35"/>')
w('</g>')

# ================================================================ squelette détaillé
w(f'<g class="cw-bones" data-layer="skeleton" fill="url(#cw-bonefill)" stroke="{BONE}" stroke-width="1" opacity=".55" stroke-linecap="round" stroke-linejoin="round">')
w('<g data-part="skeleton">')
# crâne
w('<path d="M128,50 C128,26 172,26 172,50 C172,62 168,70 166,76 L134,76 C132,70 128,62 128,50 Z"/>')
w(mirror(lambda s: f'<ellipse cx="{sx(159,s)}" cy="66" rx="6" ry="5" fill="#12060a"/>'))
w('<path d="M150,72 L146,82 H154 Z" fill="#12060a"/>')
w('<path d="M138,84 H162 V89 H138 Z"/>')
w('<path d="M141,84 V89 M144,84 V89 M147,84 V89 M150,84 V89 M153,84 V89 M156,84 V89 M159,84 V89" fill="none" stroke-width=".5"/>')
w('<path d="M132,76 Q134,98 150,101 Q166,98 168,76" fill="none" stroke-width="1.4"/>')
# colonne (cervicales -> lombaires) avec apophyses
for i, y in enumerate(range(104, 292, 8)):
    wd = 6 + min(6, i * 0.3)
    w(f'<rect x="{150 - wd/2:.1f}" y="{y}" width="{wd:.1f}" height="6" rx="1.5"/>')
    if y > 124:
        w(f'<path d="M{150 - wd/2:.1f},{y + 3} h-4 M{150 + wd/2:.1f},{y + 3} h4" fill="none" stroke-width=".8"/>')
# sacrum + coccyx
w('<path d="M142,292 L158,292 L150,320 Z"/>')
# clavicules + omoplates (en arrière, plus pâles)
w(mirror(lambda s: f'<path d="M152,124 Q{sx(178,s)},118 {sx(206,s)},132" fill="none" stroke-width="2.6"/>'))
w(mirror(lambda s: f'<path d="M{sx(178,s)},134 L{sx(202,s)},138 L{sx(186,s)},184 Z" opacity=".5"/>'))
# sternum
w('<path d="M146,130 H154 L153,196 L150,204 L147,196 Z"/>')
# côtes (10 paires)
for k in range(10):
    y = 134 + k * 8.5
    reach = 40 - abs(k - 3.5) * 2.2
    drop = 18 + k * 0.8
    float_rib = k >= 8
    end_x = 158 if not float_rib else 176
    w(mirror(lambda s, y=y, reach=reach, drop=drop, end_x=end_x:
             f'<path d="M{sx(153,s)},{y:.1f} C{sx(153 + reach,s):.1f},{y - 6:.1f} {sx(153 + reach + 4,s):.1f},{y + drop * .7:.1f} '
             f'{sx(end_x,s)},{y + drop:.1f}" fill="none" stroke-width="1.5"/>'))
w('</g>')
# bras : humérus, radius/cubitus
w('<g data-part="arms">')
w(mirror(lambda s: f'<path d="M{sx(210,s)},142 L{sx(235,s)},224" fill="none" stroke-width="4.5"/>'
                   f'<circle cx="{sx(209,s)}" cy="141" r="5"/><circle cx="{sx(236,s)}" cy="227" r="3.8"/>'
                   f'<path d="M{sx(234,s)},231 L{sx(259,s)},300 M{sx(240,s)},230 L{sx(265,s)},298" fill="none" stroke-width="2"/>'))
w('</g>')
# mains : carpes, métacarpes, phalanges, pouce
w('<g data-part="hands">')
for fx in (262, 267, 272, 277):
    w(mirror(lambda s, fx=fx: f'<path d="M{sx(fx - 2,s)},314 L{sx(fx - 1,s)},338 L{sx(fx,s)},352 L{sx(fx + 1,s)},364" fill="none" stroke-width="1.2"/>'))
w(mirror(lambda s: f'<circle cx="{sx(264,s)}" cy="307" r="2.4"/><circle cx="{sx(270,s)}" cy="307" r="2.4"/><circle cx="{sx(267,s)}" cy="311" r="2.2"/>'
                   f'<path d="M{sx(258,s)},312 L{sx(250,s)},326 L{sx(246,s)},332" fill="none" stroke-width="1.3"/>'))
w('</g>')
# bassin
w('<g data-part="skeleton">')
w(mirror(lambda s: f'<path d="M150,296 C{sx(132,s)},272 {sx(112,s)},284 {sx(116,s)},302 C{sx(118,s)},318 {sx(134,s)},324 {sx(146,s)},326 Z"/>'))
w('<path d="M138,326 Q150,338 162,326" fill="none" stroke-width="1.6"/>')
w('</g>')
# jambes : fémur, rotule, tibia/péroné, pied
w('<g data-part="legs">')
w(mirror(lambda s: f'<circle cx="{sx(165,s)}" cy="321" r="5.5"/>'
                   f'<path d="M{sx(167,s)},324 L{sx(173,s)},438" fill="none" stroke-width="5.5"/>'
                   f'<ellipse cx="{sx(173,s)}" cy="444" rx="8" ry="5"/><ellipse cx="{sx(174,s)}" cy="440" rx="3.8" ry="4.6"/>'
                   f'<path d="M{sx(171,s)},451 L{sx(170,s)},552 M{sx(180,s)},455 L{sx(178,s)},548" fill="none" stroke-width="2.4"/>'
                   f'<ellipse cx="{sx(172,s)}" cy="564" rx="7" ry="5"/>'
                   f'<path d="M{sx(174,s)},568 L{sx(186,s)},580 M{sx(176,s)},568 L{sx(190,s)},579 M{sx(172,s)},569 L{sx(181,s)},582" fill="none" stroke-width="1.2"/>'))
w('</g>')
w('</g>')

# ================================================================ système nerveux
w(f'<g class="cw-nerves" data-layer="nervous" data-part="nervous" fill="none" stroke="{YEL}" stroke-width=".9" opacity=".3">')
w('<path d="M150,70 V300"/>')
for y, dx, dy in ((130, 50, 20), (160, 40, 30), (200, 34, 26), (240, 30, 20), (300, 22, 120)):
    w(mirror(lambda s, y=y, dx=dx, dy=dy: f'<path d="M150,{y} q{(dx*s)*.5:.0f},{dy*.3:.0f} {dx*s},{dy}"/>'))
w(mirror(lambda s: f'<path d="M150,128 Q{sx(206,s)},134 {sx(232,s)},220 T{sx(268,s)},336"/>'))
w(mirror(lambda s: f'<path d="M152,300 Q{sx(170,s)},360 {sx(170,s)},450 T{sx(172,s)},570"/>'))
w('</g>')

# ================================================================ système circulatoire
w(f'<g class="cw-vessels" data-layer="circ" data-part="circ" fill="none" stroke="{HOT}" stroke-width="1.2" opacity=".38">')
w('<path d="M156,160 Q150,140 150,124 V100"/>')
w('<path d="M154,178 V292"/>')
w(mirror(lambda s: f'<path d="M152,128 Q{sx(204,s)},130 {sx(228,s)},210 Q{sx(250,s)},270 {sx(266,s)},326"/>'))
w(mirror(lambda s: f'<path d="M154,290 Q{sx(166,s)},330 {sx(168,s)},440 Q{sx(170,s)},500 {sx(170,s)},566"/>'))
w(mirror(lambda s: f'<path d="M150,104 Q{sx(162,s)},90 {sx(162,s)},70"/>'))
w('</g>')

# ================================================================ cerveau
w('<g class="cw-brain" data-layer="cortex" data-part="cortex" fill="#ffb3c6" fill-opacity=".18" stroke="#ffd0e0" stroke-width=".9" opacity=".7">')
w('<path d="M131,48 Q131,27 150,25 Q169,27 169,48 Q169,60 150,62 Q131,60 131,48 Z"/>')
w('<path d="M150,26 V61 M134,38 q8,-6 12,2 q4,8 -2,12 M166,38 q-8,-6 -12,2 q-4,8 2,12 M136,54 q6,4 10,-2 M164,54 q-6,4 -10,-2 M140,30 q4,4 8,0 M160,30 q-4,4 -8,0" fill="none"/>')
w('</g>')

w(f'<g class="cw-eyes" data-layer="face" data-part="face" fill="{CYAN}">'
  '<ellipse cx="141" cy="66" rx="3.4" ry="1.8"/><ellipse cx="159" cy="66" rx="3.4" ry="1.8"/></g>')
w(f'<g class="cw-chip" data-layer="os" data-part="os"><rect x="142" y="104" width="16" height="10" fill="#1a0a0e" stroke="{CYAN}" stroke-width="1"/>'
  f'<path d="M144,107 h12 M144,111 h12" stroke="{CYAN}" stroke-width=".8"/></g>')

w(f'<path class="cw-heart" data-part="circ" d="M156,160 c-4,-6 -14,-4 -13,5 c1,7 9,12 13,16 c4,-4 12,-9 13,-16 c1,-9 -9,-11 -13,-5 z" fill="{HOT}" filter="url(#cw-glow)"/>')

w(f'<g class="cw-nodes" fill="{CYAN}">')
for x, y in ((150, 44), (112, 140), (188, 140), (64, 228), (236, 228), (126, 448), (174, 448), (150, 300)):
    w(f'<circle class="cw-node" cx="{x}" cy="{y}" r="2.6"/>')
w('</g>')

w(f'<path class="cw-contour" data-layer="integ" d="{BODY}" fill="none" stroke="#ffc2c2" stroke-width="1.1" opacity=".6"/>')

# plan de scan : le maillage s'illumine au passage de la bande
w(f'<g mask="url(#cw-scanmask)"><use href="#cw-meshlines" class="cw-meshlit" fill="none" stroke="{CYAN}" stroke-width=".9"/></g>')
w('<g clip-path="url(#cw-clip)"><rect class="cw-scan" x="0" y="0" width="300" height="3" fill="#fff" opacity=".55"/></g>')
w(f'<rect class="cw-scan" x="-20" y="0" width="340" height="1" fill="{CYAN}" opacity=".7"/>')

w('</g>')  # cw-tilt

HITS = [
    ('cortex', '<ellipse cx="150" cy="40" rx="28" ry="24"/>'),
    ('face', '<rect x="124" y="60" width="52" height="40"/>'),
    ('os', '<rect x="136" y="100" width="28" height="20"/>'),
    ('circ', '<rect x="112" y="122" width="76" height="80"/>'),
    ('nervous', '<rect x="114" y="202" width="72" height="80"/>'),
    ('skeleton', '<rect x="116" y="282" width="68" height="46"/>'),
    ('arms', '<polygon points="196,124 232,128 270,300 246,306 202,190"/><polygon points="104,124 68,128 30,300 54,306 98,190"/>'),
    ('hands', '<rect x="244" y="302" width="44" height="64"/><rect x="12" y="302" width="44" height="64"/>'),
    ('legs', '<rect x="104" y="328" width="92" height="262"/>'),
]
w('<g class="cw-hits" fill="#000" opacity="0">')
for z, shape in HITS:
    w(f'<g data-hit="{z}" pointer-events="all">{shape}</g>')
w('</g>')

w('</svg>')

svg = '\n'.join(o)
assert '`' not in svg and '${' not in svg
open(sys.argv[1], 'w', encoding='utf-8').write(svg)
print(len(svg), 'chars')
