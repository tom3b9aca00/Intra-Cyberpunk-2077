"""Bâtiment « street cyberpunk » en SVG, animable (classes bd-*).

Usage : python3 gen_building2.py sortie.svg
"""
import random
import sys

random.seed(2077)

LIME, CYAN, MAG, RED, AMBER = '#defe47', '#00b3fe', '#fe00fe', '#ff2a4a', '#ffb347'
JP = "Yu Gothic, Meiryo, Hiragino Sans, Noto Sans JP, sans-serif"
MONO = "Kode Mono, Consolas, monospace"

out = []
w = out.append


# ---------------------------------------------------------------- helpers
def grime(x, y, wd, ht, n=10, drips=6):
    """Taches et coulures sombres pour salir un mur."""
    for _ in range(n):
        cx = random.uniform(x, x + wd)
        cy = random.uniform(y, y + ht)
        w(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{random.uniform(6, 22):.0f}" '
          f'ry="{random.uniform(3, 10):.0f}" fill="#000" opacity="{random.uniform(.12, .3):.2f}"/>')
    for _ in range(drips):
        dx = random.uniform(x + 4, x + wd - 4)
        ln = random.uniform(10, ht * .6)
        w(f'<rect x="{dx:.0f}" y="{y}" width="{random.choice((1.5, 2, 3))}" height="{ln:.0f}" '
          f'fill="#000" opacity="{random.uniform(.18, .35):.2f}"/>')


def panels(x, y, wd, ht, step=38):
    """Joints de panneaux métalliques / béton."""
    xx = x + step
    while xx < x + wd - 4:
        w(f'<line x1="{xx:.0f}" y1="{y}" x2="{xx:.0f}" y2="{y+ht}" stroke="#0c0c10" stroke-width="1.5" opacity=".8"/>')
        xx += step
    w(f'<line x1="{x}" y1="{y+ht/2:.0f}" x2="{x+wd}" y2="{y+ht/2:.0f}" stroke="#0c0c10" stroke-width="1" opacity=".5"/>')


def roof(x0, x1, ye, yt, r0, r1, fill, rib, n=18):
    """Toit en tôle ondulée aux bords relevés + rouille."""
    d = (f'M{x0},{ye-14} Q{x0+45},{ye+4} {x0+95},{ye+2} L{x1-95},{ye+2} '
         f'Q{x1-45},{ye+4} {x1},{ye-14} L{r1},{yt} L{r0},{yt} Z')
    w(f'<path d="{d}" fill="{fill}"/>')
    for i in range(n + 1):
        t = i / n
        xa = r0 + (r1 - r0) * t
        xb = (x0 + 60) + (x1 - 120 - x0) * t
        w(f'<line x1="{xa:.1f}" y1="{yt}" x2="{xb:.1f}" y2="{ye}" stroke="{rib}" stroke-width="2.4"/>')
    # plaques de rouille
    for _ in range(4):
        t = random.uniform(.1, .9)
        cx = r0 + (r1 - r0) * t + random.uniform(-30, 30)
        cy = yt + (ye - yt) * random.uniform(.3, .8)
        w(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{random.uniform(14, 30):.0f}" ry="{random.uniform(4, 8):.0f}" '
          f'fill="#4a1f14" opacity=".22"/>')
    w(f'<path d="M{x0},{ye-14} Q{x0+45},{ye+4} {x0+95},{ye+2} L{x1-95},{ye+2} Q{x1-45},{ye+4} {x1},{ye-14}" '
      f'fill="none" stroke="#08080a" stroke-width="8" stroke-linecap="round"/>')
    w(f'<rect x="{r0-6}" y="{yt-6}" width="{r1-r0+12}" height="8" fill="#0d0d10"/>')
    # gouttes sous l'avant-toit
    for _ in range(5):
        dx = random.uniform(x0 + 70, x1 - 70)
        w(f'<rect class="bd-drip" style="animation-delay:{-random.uniform(0, 3):.1f}s" '
          f'x="{dx:.0f}" y="{ye+4}" width="1.6" height="5" fill="#9fdcff" opacity=".7"/>')


def cable(x1, y1, x2, y2, sag, color='#050507', width=2.2):
    mx, my = (x1 + x2) / 2, max(y1, y2) + sag
    w(f'<path d="M{x1},{y1} Q{mx:.0f},{my:.0f} {x2},{y2}" fill="none" stroke="{color}" stroke-width="{width}"/>')


def neon_text(txt, x, y, size, color, cls='bd-flick', style='', family=JP, extra=''):
    w(f'<text class="{cls}" style="{style}" x="{x}" y="{y}" text-anchor="middle" font-size="{size}" '
      f'font-weight="800" fill="{color}" filter="url(#bd-glow)" font-family="{family}" {extra}>{txt}</text>')


def fan(cx, cy, r, delay=0.0):
    w(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b0b0e" stroke="#3a3c44" stroke-width="2"/>')
    w(f'<g class="bd-fan" style="animation-delay:{delay}s;transform-origin:{cx}px {cy}px">')
    for a in (0, 120, 240):
        w(f'<path d="M{cx},{cy} q{r*.9:.1f},-{r*.25:.1f} {r*.8:.1f},{r*.35:.1f} z" fill="#4a4d56" '
          f'transform="rotate({a} {cx} {cy})"/>')
    w('</g>')
    w(f'<circle cx="{cx}" cy="{cy}" r="{r*.18:.1f}" fill="#2a2b31"/>')


# ---------------------------------------------------------------- svg
w('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640" class="bd-svg">')
w(f'''<defs>
  <linearGradient id="bd-conc" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2a2a31"/><stop offset="1" stop-color="#16161b"/>
  </linearGradient>
  <linearGradient id="bd-side" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#0f0f13"/><stop offset="1" stop-color="#1d1d23"/>
  </linearGradient>
  <linearGradient id="bd-warm" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffcf8a"/><stop offset="1" stop-color="#e0603a"/>
  </linearGradient>
  <linearGradient id="bd-pink" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ff9ad5"/><stop offset="1" stop-color="#b0306e"/>
  </linearGradient>
  <linearGradient id="bd-tv" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#6fe3ff"/><stop offset="1" stop-color="#1b5d9e"/>
  </linearGradient>
  <linearGradient id="bd-holo" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset="1" stop-color="{MAG}" stop-opacity=".25"/>
  </linearGradient>
  <linearGradient id="bd-shut" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#4a4d55"/><stop offset="1" stop-color="#2a2c32"/>
  </linearGradient>
  <pattern id="bd-dots" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="4" fill="#000" opacity=".4"/><rect x="1" y="1" width="2" height="2" fill="#000" opacity="0"/>
  </pattern>
  <pattern id="bd-scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1.5" fill="#fff" opacity=".18"/>
  </pattern>
  <clipPath id="bd-clip-win"><rect x="166" y="264" width="84" height="64"/></clipPath>
  <clipPath id="bd-clip-led"><rect x="300" y="420" width="238" height="26"/></clipPath>
  <clipPath id="bd-clip-holo"><rect x="476" y="256" width="58" height="82"/></clipPath>
  <clipPath id="bd-clip-all"><rect width="640" height="640"/></clipPath>
  <filter id="bd-glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="2.6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="bd-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
</defs>''')

# ---------------------------------------------------------------- câbles arrière
cable(0, 210, 215, 140, 40)
cable(0, 250, 150, 250, 26, '#0a0a0d', 1.6)
cable(640, 300, 500, 248, 34)
cable(640, 360, 545, 430, 22, '#0a0a0d', 1.6)

# ---------------------------------------------------------------- sol + flaque
w('<polygon points="30,574 610,574 626,592 14,592" fill="#1c1c21"/>')
for i in range(1, 12):
    x = 30 + i * 580 / 12
    w(f'<line x1="{x:.0f}" y1="574" x2="{x-8:.0f}" y2="592" stroke="#111114" stroke-width="1.5"/>')
w('<rect x="14" y="592" width="612" height="14" fill="#0d0d10"/>')
w('<ellipse cx="300" cy="584" rx="120" ry="7" fill="#07070a" opacity=".9"/>')
w('<g class="bd-puddle">')
for x, c in ((215, MAG), (250, LIME), (300, RED), (400, CYAN), (390, MAG)):
    w(f'<rect x="{x}" y="578" width="{random.choice((4, 6, 8))}" height="12" fill="{c}" opacity=".55" filter="url(#bd-soft)"/>')
w('</g>')

# ---------------------------------------------------------------- RDC
w('<rect x="95" y="425" width="450" height="150" fill="url(#bd-conc)"/>')
w('<polygon points="95,425 70,440 70,575 95,575" fill="url(#bd-side)"/>')
panels(95, 425, 450, 150, 45)
grime(95, 425, 450, 150, 12, 8)
for x in (95, 255, 352, 452, 540):
    w(f'<rect x="{x}" y="425" width="7" height="150" fill="#0b0b0e"/>')

# rideau métallique à moitié levé + graffitis
w('<rect x="104" y="462" width="148" height="113" fill="#07070a"/>')
w('<rect x="104" y="462" width="148" height="44" fill="url(#bd-warm)" opacity=".35"/>')
w('<rect x="104" y="500" width="148" height="75" fill="url(#bd-shut)"/>')
for y in range(504, 575, 6):
    w(f'<line x1="104" y1="{y}" x2="252" y2="{y}" stroke="#1d1e23" stroke-width="2"/>')
w('<rect x="104" y="498" width="148" height="5" fill="#16171b"/>')
w(f'<text x="150" y="556" font-size="40" font-weight="900" fill="{MAG}" opacity=".85" '
  f'transform="rotate(-8 150 545)" font-family="Impact, Arial Black, sans-serif" letter-spacing="-2">42</text>')
w(f'<path d="M196,530 c10,-14 18,12 28,-4 s8,18 18,2" fill="none" stroke="{LIME}" stroke-width="3" opacity=".8"/>')
w(f'<path d="M118,566 l10,-6 l6,6 l8,-8" fill="none" stroke="{CYAN}" stroke-width="2" opacity=".7"/>')
for x, y, c in ((230, 512, '#e8e8e8'), (112, 515, LIME), (236, 560, RED)):
    w(f'<rect x="{x}" y="{y}" width="10" height="7" fill="{c}" opacity=".75" transform="rotate(12 {x} {y})"/>')

# entrée éclairée + noren
w('<rect x="264" y="456" width="86" height="119" fill="url(#bd-warm)"/>')
w('<rect x="264" y="530" width="86" height="45" fill="#3a1a12" opacity=".55"/>')
for i in range(4):
    w(f'<rect class="bd-noren" style="animation-delay:{-i*.4:.1f}s" x="{266+i*21}" y="456" width="19" height="34" fill="#a3122a"/>')
neon_text('麺', 286, 480, 14, '#ffe0e0', cls='', family=JP)
neon_text('処', 328, 480, 14, '#ffe0e0', cls='', family=JP)

# vitrine + OPEN cassé
w('<rect x="362" y="458" width="84" height="80" fill="#0a0d12"/>')
w('<rect x="362" y="458" width="84" height="80" fill="url(#bd-tv)" opacity=".12"/>')
w('<line x1="370" y1="462" x2="392" y2="536" stroke="#fff" stroke-width="2" opacity=".08"/>')
w(f'<rect x="366" y="474" width="76" height="28" rx="6" fill="none" stroke="{RED}" stroke-width="2" opacity=".5"/>')
w(f'<text x="374" y="496" font-size="19" font-weight="800" fill="{RED}" filter="url(#bd-glow)" '
  f'font-family="{MONO}">OP</text>')
w(f'<text class="bd-broken" x="402" y="496" font-size="19" font-weight="800" fill="{RED}" filter="url(#bd-glow)" '
  f'font-family="{MONO}">EN</text>')
w('<rect x="362" y="540" width="84" height="35" fill="#121217"/>')
neon_text('24/7', 404, 562, 12, LIME, style='animation-duration:7.7s', family=MONO)

# distributeur
w('<rect x="462" y="462" width="72" height="113" rx="2" fill="#15161b" stroke="#2b2d34" stroke-width="2"/>')
w(f'<rect class="bd-screen" style="animation-delay:.6s" x="470" y="470" width="56" height="34" fill="{LIME}" opacity=".85" filter="url(#bd-glow)"/>')
w('<rect x="470" y="470" width="56" height="34" fill="url(#bd-scan)"/>')
w(f'<text x="498" y="492" text-anchor="middle" font-size="11" font-weight="800" fill="#0b0b0f" font-family="{MONO}">SODA</text>')
for i, c in enumerate((RED, AMBER, CYAN, MAG)):
    w(f'<circle cx="{476+i*14}" cy="516" r="3.5" fill="{c}"/>')
w('<rect x="470" y="528" width="56" height="7" fill="#08080b"/>')
w('<rect x="478" y="548" width="40" height="18" fill="#08080b"/>')
w('<rect x="534" y="480" width="4" height="60" fill="#22242a"/>')  # câble du distributeur

# sacs poubelle, caisse, barils
w('<ellipse cx="45" cy="562" rx="24" ry="17" fill="#121614"/>')
w('<ellipse cx="72" cy="566" rx="18" ry="13" fill="#0d100f"/>')
w('<path d="M38,548 q6,-10 12,0" fill="none" stroke="#2a302c" stroke-width="2"/>')
w('<rect x="560" y="540" width="44" height="36" fill="#3b2c1e"/>')
w('<path d="M560,540 L604,576 M604,540 L560,576" stroke="#241a11" stroke-width="3"/>')
for x in (608,):
    w(f'<rect x="{x}" y="548" width="16" height="28" fill="#4b4f2a"/>')
for x, y in ((24, 540), (614, 552)):
    pass
w(f'<rect x="20" y="526" width="20" height="50" fill="#3c3f44"/>')
w(f'<rect x="20" y="534" width="20" height="6" fill="{AMBER}" opacity=".8"/>')
w('<rect x="20" y="534" width="20" height="6" fill="url(#bd-dots)"/>')

# ---------------------------------------------------------------- enseignes sous le grand toit
w('<rect x="108" y="416" width="168" height="34" fill="#09090c" stroke="#24242b" stroke-width="2"/>')
neon_text('BAR', 160, 442, 22, MAG, style='animation-duration:5.1s', family=MONO)
neon_text('酒場', 236, 442, 21, CYAN, style='animation-duration:8.4s;animation-delay:-3s')

# panneau LED défilant
w('<rect x="296" y="416" width="246" height="34" fill="#050507" stroke="#24242b" stroke-width="2"/>')
TICK = 'NIGHT CITY ✦ RAMEN 24/7 ✦ 夜市 ✦ NO CHROME NO ENTRY ✦ EDDIES ONLY ✦ '
w('<g clip-path="url(#bd-clip-led)">')
w('<g class="bd-ticker">')
for off in (0, 620):
    w(f'<text x="{300+off}" y="440" font-size="17" font-weight="700" fill="{LIME}" '
      f'font-family="{MONO}" textLength="620" lengthAdjust="spacingAndGlyphs" filter="url(#bd-glow)">{TICK}</text>')
w('</g>')
w('<rect x="300" y="420" width="238" height="26" fill="url(#bd-dots)"/>')
w('</g>')

# ---------------------------------------------------------------- grand toit
roof(28, 612, 412, 350, 150, 490, '#1a1a1f', '#26262d', n=26)
w(f'<polygon class="bd-roofglow" points="120,394 260,362 300,374 168,410" fill="{CYAN}" opacity=".35" filter="url(#bd-soft)"/>')

# ---------------------------------------------------------------- étage
w('<rect x="150" y="245" width="350" height="108" fill="url(#bd-conc)"/>')
w('<polygon points="150,245 128,258 128,353 150,353" fill="url(#bd-side)"/>')
panels(150, 245, 350, 108, 40)
grime(150, 245, 350, 108, 9, 6)

# fenêtre avec silhouette
w('<rect x="166" y="264" width="84" height="64" fill="url(#bd-pink)"/>')
w('<g clip-path="url(#bd-clip-win)"><g class="bd-walker">')
w('<g fill="#14060c" opacity=".92">'
  '<circle cx="150" cy="286" r="9"/>'
  '<path d="M134,330 Q134,300 150,298 Q166,300 166,330 Z"/>'
  '<path d="M157,282 q8,-8 4,6 z"/>'  # mèche / capuche
  '</g>'
  '<circle class="bd-cig" cx="162" cy="292" r="1.6" fill="#ffb347" filter="url(#bd-glow)"/>')
w('</g></g>')
for y in range(268, 328, 7):  # stores
    w(f'<line x1="166" y1="{y}" x2="250" y2="{y}" stroke="#3a0f22" stroke-width="2.2" opacity=".75"/>')
w('<rect x="166" y="264" width="84" height="64" fill="none" stroke="#08080a" stroke-width="5"/>')

# fenêtre TV
w('<rect class="bd-tvwin" x="300" y="262" width="148" height="52" fill="url(#bd-tv)"/>')
for i in range(1, 6):
    x = 300 + i * 148 / 6
    w(f'<line x1="{x:.0f}" y1="262" x2="{x:.0f}" y2="314" stroke="#0b1a2a" stroke-width="2.5"/>')
w('<rect x="300" y="262" width="148" height="52" fill="none" stroke="#08080a" stroke-width="5"/>')

# clims empilées
for x, d in ((300, 0), (352, -.7)):
    w(f'<rect x="{x}" y="320" width="46" height="28" fill="#3a3d45" stroke="#1e2025" stroke-width="2"/>')
    fan(x + 15, 334, 10, d)
    for yy in range(324, 346, 5):
        w(f'<line x1="{x+29}" y1="{yy}" x2="{x+42}" y2="{yy}" stroke="#25272d" stroke-width="2"/>')
w(f'<rect class="bd-flick" style="animation-duration:6.2s" x="404" y="346" width="72" height="4" fill="{MAG}" filter="url(#bd-glow)"/>')
w('<path d="M404,334 H470 V352" fill="none" stroke="#141418" stroke-width="4"/>')

# holo-pub (droite)
w('<rect x="472" y="252" width="66" height="90" fill="#0a0a0d" stroke="#2c2c34" stroke-width="2"/>')
w('<g class="bd-holo" clip-path="url(#bd-clip-holo)">')
w('<rect x="476" y="256" width="58" height="82" fill="url(#bd-holo)"/>')
w(f'<path d="M486,294 Q505,276 524,294 Q505,312 486,294 Z" fill="none" stroke="{CYAN}" stroke-width="2.5" filter="url(#bd-glow)"/>')
w(f'<circle cx="505" cy="294" r="6" fill="{MAG}" filter="url(#bd-glow)"/>')
w(f'<text x="505" y="326" text-anchor="middle" font-size="9" font-weight="700" fill="{CYAN}" font-family="{MONO}">OPTIKS</text>')
w('<rect class="bd-scanline" x="476" y="256" width="58" height="10" fill="#fff" opacity=".18"/>')
w('<rect x="476" y="256" width="58" height="82" fill="url(#bd-scan)"/>')
w('</g>')

# ---------------------------------------------------------------- second toit + paraboles
roof(108, 562, 254, 205, 220, 450, '#1c1b20', '#2a2930', n=20)
w('<g transform="translate(512 214) rotate(-20)">'
  '<ellipse cx="0" cy="0" rx="18" ry="8" fill="#5c5f66"/><line x1="0" y1="0" x2="0" y2="16" stroke="#3a3c42" stroke-width="3"/></g>')

# ---------------------------------------------------------------- tour
w('<rect x="215" y="118" width="240" height="92" fill="url(#bd-conc)"/>')
w('<polygon points="215,118 200,128 200,210 215,210" fill="url(#bd-side)"/>')
grime(215, 118, 240, 92, 6, 5)
fan(252, 162, 22, -.3)
w(f'<circle cx="252" cy="162" r="24" fill="none" stroke="{LIME}" stroke-width="2" class="bd-flick" '
  f'style="animation-duration:9.1s" filter="url(#bd-glow)"/>')
# grande enseigne néon
w('<rect x="294" y="126" width="152" height="68" fill="#08070a" stroke="#2a1530" stroke-width="2"/>')
w(f'<rect x="300" y="132" width="140" height="56" fill="none" stroke="{LIME}" stroke-width="2.5" '
  f'class="bd-flick" style="animation-duration:12.3s" filter="url(#bd-glow)"/>')
neon_text('夜市', 370, 172, 36, MAG, cls='bd-flick bd-big', extra='letter-spacing="10"')
neon_text('NIGHT MARKET', 370, 186, 9, LIME, cls='', family=MONO, extra='letter-spacing="2"')

# ---------------------------------------------------------------- toit du haut
roof(184, 486, 124, 88, 252, 420, '#1a1a1f', '#26262d', n=12)
w('<line x1="402" y1="80" x2="402" y2="34" stroke="#2a2a2e" stroke-width="3"/>')
w('<line x1="390" y1="50" x2="414" y2="50" stroke="#2a2a2e" stroke-width="2"/>')
w('<line x1="394" y1="62" x2="410" y2="62" stroke="#2a2a2e" stroke-width="2"/>')
w(f'<circle class="bd-blink" cx="402" cy="32" r="4" fill="{RED}" filter="url(#bd-glow)"/>')
w('<g transform="translate(440 76) rotate(25)">'
  '<ellipse cx="0" cy="0" rx="16" ry="7" fill="#6a6d75"/><line x1="0" y1="0" x2="0" y2="12" stroke="#3a3c42" stroke-width="3"/></g>')
w('<rect x="266" y="64" width="12" height="24" fill="#33343a"/>')
for i in range(4):
    w(f'<circle class="bd-steam" style="animation-delay:{-i*1.1:.1f}s" cx="272" cy="60" r="7" fill="#b9bcc6"/>')

# ---------------------------------------------------------------- enseigne verticale
w('<path d="M215,150 H96 M215,178 L120,152" stroke="#1c1c21" stroke-width="5" fill="none"/>')
w('<rect x="56" y="138" width="44" height="236" rx="3" fill="#07070a" stroke="#1f1f26" stroke-width="3"/>')
w(f'<rect x="60" y="142" width="36" height="228" fill="none" stroke="{CYAN}" stroke-width="2" '
  f'class="bd-flick" style="animation-duration:7.3s" filter="url(#bd-glow)"/>')
w('<line x1="78" y1="138" x2="78" y2="104" stroke="#1c1c21" stroke-width="3"/>')
for i, ch in enumerate('電脳酒場BAR'):
    col = MAG if i < 4 else LIME
    fam = JP if i < 4 else MONO
    w(f'<text class="bd-vg" style="animation-delay:{i*0.22:.2f}s" x="78" y="{170 + i*30}" text-anchor="middle" '
      f'font-size="22" font-weight="800" fill="{col}" filter="url(#bd-glow)" font-family="{fam}">{ch}</text>')

# ---------------------------------------------------------------- câbles avant + pluie
cable(70, 440, 0, 400, 20)
cable(612, 398, 640, 420, 8)
cable(95, 300, 150, 290, 14, '#0a0a0d', 1.6)
w('<g clip-path="url(#bd-clip-all)"><g class="bd-rain">')
drops = [(random.uniform(0, 660), random.uniform(0, 640), random.uniform(10, 22), random.uniform(.15, .4))
         for _ in range(36)]
for dy in (0, -640):  # deux copies : boucle sans saut
    for x, y, ln, op in drops:
        w(f'<line x1="{x:.0f}" y1="{y+dy:.0f}" x2="{x-3:.0f}" y2="{y+dy+ln:.0f}" stroke="#a9d8ff" stroke-width="1" opacity="{op:.2f}"/>')
w('</g></g>')

w('</svg>')

svg = '\n'.join(out)
assert '`' not in svg and '${' not in svg
open(sys.argv[1], 'w', encoding='utf-8').write(svg)
print(len(svg), 'chars')
