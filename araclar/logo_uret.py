# Zeran logosunu SVG olarak üretir: orijinal logodan ölçülen kutulara göre.
# Kullanım: python logo_uret2.py CormorantGaramond-Bold.ttf cikti.svg
# Z, e, r, n: Cormorant Garamond Bold (SIL OFL) hatları, ölçülen kutulara oturtulur.
# A: orijinaldeki kuyruklu biçimiyle elle çizilir.
import math, random, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, CIKTI = sys.argv[1], sys.argv[2]
t = TTFont(FONT); gs = t.getGlyphSet(); cmap = t.getBestCmap()
BASE = 355.0
# harf: (sol x, sağ x, üst y, alt y)  — 600x600 kutuda, orijinalden ölçüldü
KUTU = {"Z": (60, 166, 209, 355), "e": (171, 244, 262, 357), "r": (248, 312, 261, 355), "n": (458, 561, 257, 355)}

def harf(ch):
    g = cmap[ord(ch)]
    bp = BoundsPen(gs); gs[g].draw(bp); x0, y0, x1, y1 = bp.bounds
    L, R, T, B = KUTU[ch]
    sx = (R - L) / (x1 - x0); sy = (B - T) / (y1 - y0)
    pen = SVGPathPen(gs)
    gs[g].draw(TransformPen(pen, (sx, 0, 0, -sy, L - x0 * sx, B + y0 * sy)))
    return pen.getCommands()

yollar = [harf(c) for c in "Zern"]

# A (orijinalden): ince sol bacak + taban tırnağı, soldan taşan kavisli yatay çizgi,
# kalın sağ bacak tabanı geçip n'nin altına kıvrılan kuyruğa dönüşür.
A_dolgu = [
    # kalın sağ bacak + kuyruk
    "M369,211 L386,197 L446,334 C457,367 480,389 513,398 C469,403 437,386 424,350 Z",
    # ince sol bacak
    "M375,207 L379,215 L343,352 L337,352 Z",
    # sol taban tırnağı
    "M321,355 L357,355 L357,352 C349,351 345,349 343,345 L337,345 C334,349 329,351 321,352 Z",
    # tepe ucu (hafif sola taşan sivri)
    "M368,212 L383,198 L376,212 Z",
]
A_cizgi = "M347,314 C366,327 393,327 416,314"   # yatay çizgi (kavisli, soldan taşar)

random.seed(11)
# kavis: soldan sönük başlar, ortada en alçak, sağda parlak ışık noktası
def kavis_y(x):
    u = (x - 70) / (545 - 70)
    return 440 + 62 * math.sin(math.pi * u * 0.88) - 30 * u
toz = []
for i in range(1100):
    u = random.random() ** 0.8
    x = 70 + u * 490
    yayilim = 5 + 26 * (1 - u) ** 1.1
    y = kavis_y(x) + abs(random.gauss(0, yayilim)) * (1 if random.random() < .7 else -0.6)
    r = abs(random.gauss(0.8, 0.5)) + 0.25
    op = min(1, (0.2 + random.random() * 0.8) * (0.35 + 0.65 * u))
    toz.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" opacity="{op:.2f}"/>')
for i in range(24):  # seyrek yıldız tozu (üst bölge)
    x, y = 90 + random.random() * 420, 70 + random.random() * 120
    toz.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.5+random.random()*0.8:.2f}" opacity="{0.15+random.random()*0.35:.2f}"/>')

pts = [(x, kavis_y(x)) for x in range(70, 548, 6)]
kavis_yol = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
# şerit: sağa doğru kalınlaşan dolgu (üst kenar - alt kenar)
ust = [(x, y - 0.6 - 3.4 * ((x - 70) / 478) ** 1.2) for x, y in pts]
alt = [(x, y + 0.6 + 3.4 * ((x - 70) / 478) ** 1.2) for x, y in reversed(pts)]
serit = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ust + alt) + " Z"

def isin(cx, cy, uz, en):
    """dört kollu ince ışık (uz: dikey yarı boy, en: yatay yarı boy)"""
    w = 1.6
    return (f"M{cx},{cy-uz} L{cx+w},{cy-w} L{cx+en},{cy} L{cx+w},{cy+w} "
            f"L{cx},{cy+uz} L{cx-w},{cy+w} L{cx-en},{cy} L{cx-w},{cy-w} Z")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" role="img" aria-label="ZerAn">
  <defs>
    <linearGradient id="za-yazi" x1="0" y1="198" x2="0" y2="402" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FBEBB0"/>
      <stop offset=".3" stop-color="#E9C46F"/>
      <stop offset=".55" stop-color="#C9973D"/>
      <stop offset=".72" stop-color="#F4D88F"/>
      <stop offset=".86" stop-color="#C08E3A"/>
      <stop offset="1" stop-color="#8E6829"/>
    </linearGradient>
    <linearGradient id="za-cember" x1="0" y1="0" x2="600" y2="600" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#F8E29C"/>
      <stop offset=".28" stop-color="#C38F38"/>
      <stop offset=".5" stop-color="#F6DA92"/>
      <stop offset=".75" stop-color="#A27630"/>
      <stop offset="1" stop-color="#EDCB7B"/>
    </linearGradient>
    <radialGradient id="za-zemin" cx=".5" cy=".4" r=".62">
      <stop offset="0" stop-color="#1A1610"/>
      <stop offset=".7" stop-color="#0A0806"/>
      <stop offset="1" stop-color="#040302"/>
    </radialGradient>
    <radialGradient id="za-isik">
      <stop offset="0" stop-color="#FFF8E0"/>
      <stop offset=".2" stop-color="#FFD98A" stop-opacity=".75"/>
      <stop offset=".55" stop-color="#E9A93F" stop-opacity=".22"/>
      <stop offset="1" stop-color="#E9A93F" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="za-kavis" x1="70" y1="0" x2="548" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#C99645" stop-opacity="0"/>
      <stop offset=".3" stop-color="#D9A752" stop-opacity=".55"/>
      <stop offset=".75" stop-color="#F0C46C" stop-opacity=".95"/>
      <stop offset="1" stop-color="#FFF3CF"/>
    </linearGradient>
    <clipPath id="za-daire"><circle cx="300" cy="300" r="286"/></clipPath>
    <filter id="za-bulanik" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
    <filter id="za-yumusak" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="1.4"/></filter>
    <filter id="za-yazi-isik" x="-5%" y="-5%" width="110%" height="110%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/>
      <feFlood flood-color="#E2A84A" flood-opacity=".35"/><feComposite in2="b" operator="in" result="p"/>
      <feMerge><feMergeNode in="p"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <circle cx="300" cy="300" r="300" fill="url(#za-cember)"/>
  <circle cx="300" cy="300" r="287" fill="url(#za-zemin)"/>
  <circle cx="300" cy="300" r="287" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="2.5"/>

  <g id="za-kavis-grubu" clip-path="url(#za-daire)">
    <path d="{kavis_yol}" fill="none" stroke="url(#za-kavis)" stroke-width="34" opacity=".45" filter="url(#za-bulanik)"/>
    <path d="{kavis_yol}" fill="none" stroke="url(#za-kavis)" stroke-width="9" opacity=".85" filter="url(#za-yumusak)"/>
    <path d="{serit}" fill="url(#za-kavis)"/>
    <g fill="#F4D389">{''.join(toz)}</g>
    <circle cx="545" cy="423" r="48" fill="url(#za-isik)"/>
    <path d="{isin(545,423,16,40)}" fill="#FFF6DA"/>
    <circle cx="545" cy="423" r="3.2" fill="#FFFFFF"/>
  </g>

  <g fill="url(#za-yazi)" filter="url(#za-yazi-isik)">
    {''.join(f'<path d="{p}"/>' for p in yollar)}
    {''.join(f'<path d="{p}"/>' for p in A_dolgu)}
    <path d="{A_cizgi}" fill="none" stroke="url(#za-yazi)" stroke-width="3.3" stroke-linecap="round"/>
  </g>

  <g id="za-parilti">
    <circle cx="477" cy="160" r="56" fill="url(#za-isik)"/>
    <path d="{isin(477,160,58,46)}" fill="#FFF3CC"/>
    <path d="{isin(477,160,10,10)}" fill="#FFFFFF" transform="rotate(45 477 160)"/>
    <circle cx="477" cy="160" r="4.5" fill="#FFFFFF"/>
    <circle cx="501" cy="197" r="2.6" fill="#F9DE97"/><circle cx="521" cy="176" r="1.8" fill="#F9DE97" opacity=".8"/><circle cx="412" cy="106" r="1.6" fill="#F9DE97" opacity=".7"/>
  </g>
</svg>
'''
open(CIKTI, "w").write(svg)

# Şeffaf zeminli yazı sürümü (üst menü): yazı + parıltı + kavis
defs = svg[svg.index("<defs>"):svg.index("</defs>") + 7]
yazi = svg[svg.index('<g fill="url(#za-yazi)"'):svg.index('<g id="za-parilti">')]
parilti = svg[svg.index('<g id="za-parilti">'):svg.index("</svg>")]
kavis = svg[svg.index('<g id="za-kavis-grubu"'):svg.index('<g fill="url(#za-yazi)"')]
kavis_acik = kavis.replace(' clip-path="url(#za-daire)"', "")
open(CIKTI.replace(".svg", "-yazi.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="44 92 548 412" role="img" aria-label="ZerAn">\n  {defs}\n  {kavis_acik}{yazi}{parilti}</svg>\n')
print("tamam")
