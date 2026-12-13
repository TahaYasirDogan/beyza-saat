# Zeran logosunu SVG olarak üretir. Kullanım: python logo_uret.py CormorantGaramond-Bold.ttf cikti.svg
# Font: Cormorant Garamond Bold (SIL OFL), Google Fonts. Harfler path olarak gömülür; font dosyası siteye eklenmez.
"""Zeran logosunu SVG olarak üretir (Cormorant Garamond harf hatları path'e çevrilir)."""
import math, random, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT = sys.argv[1]
CIKTI = sys.argv[2]
t = TTFont(FONT)
gs = t.getGlyphSet()
cmap = t.getBestCmap()
hmtx = t["hmtx"]

KELIME = "ZerAn"
CAP = 150.0                      # Z yüksekliği (px, 600'lük kutuda)
capH = t["OS/2"].sCapHeight or 630
S = CAP / capH
BASE = 356.0
IZ = {"Z": 0, "e": -6, "r": -4, "A": -10, "n": -4}   # harf arası düzeltme (birim)

# genişliği hedefe (≈480px) oturt
ham = sum(hmtx[cmap[ord(ch)]][0] for ch in KELIME)
S = 505.0 / ham
IZ = {k: v * S / 0.24 for k, v in IZ.items()}
genislik = (ham * S + sum(IZ.values())) / S
x0 = 300 - genislik * S / 2 - 6

yollar = []
x = x0
A_sag_ayak = None
for ch in KELIME:
    g = cmap[ord(ch)]
    pen = SVGPathPen(gs)
    tp = TransformPen(pen, (S, 0, 0, -S, x, BASE))
    gs[g].draw(tp)
    yollar.append(pen.getCommands())
    if ch == "A":
        bp = BoundsPen(gs); gs[g].draw(bp)
        xmin, ymin, xmax, ymax = bp.bounds
        A_sag_ayak = (x + xmax * S, BASE)
    x += hmtx[g][0] * S + IZ[ch]

ax, ay = A_sag_ayak
# A'nın sağ ayağından n'nin altına kıvrılan kuyruk (incelen kalem darbesi)
kuyruk = (f"M{ax-16:.1f},{ay-2:.1f} "
          f"C{ax-4:.1f},{ay+22:.1f} {ax+24:.1f},{ay+44:.1f} {ax+62:.1f},{ay+42:.1f} "
          f"C{ax+30:.1f},{ay+36:.1f} {ax+6:.1f},{ay+18:.1f} {ax-6:.1f},{ay-2:.1f} Z")

random.seed(7)
# parıltılı kavis üzerinde noktalar
noktalar = []
for i in range(420):
    u = random.random()
    px = 70 + u * 480
    # kavis: sol altta başlar, ortada en alçak, sağda yükselir
    py = 438 + 62 * math.sin(math.pi * u * 0.9) - 34 * u + random.gauss(0, 4 + 13 * (1 - u) ** 1.5)
    r = abs(random.gauss(0.9, 0.55)) + 0.2
    op = min(1, 0.25 + random.random() * 0.75) * (0.45 + 0.55 * u)
    noktalar.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.2f}" opacity="{op:.2f}"/>')
# arka planda seyrek yıldız tozu
for i in range(28):
    a = random.random() * 2 * math.pi; d = 150 + random.random() * 120
    px, py = 300 + math.cos(a) * d * 0.9, 250 + math.sin(a) * d * 0.7
    if 170 < py < 380: continue
    noktalar.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.5+random.random()*0.9:.2f}" opacity="{0.2+random.random()*0.4:.2f}"/>')

def yildiz(cx, cy, uzun, kisa, kalin):
    return (f"M{cx},{cy-uzun} Q{cx+kalin*0.25},{cy-kalin*0.25} {cx+kisa},{cy} "
            f"Q{cx+kalin*0.25},{cy+kalin*0.25} {cx},{cy+uzun} "
            f"Q{cx-kalin*0.25},{cy+kalin*0.25} {cx-kisa},{cy} "
            f"Q{cx-kalin*0.25},{cy-kalin*0.25} {cx},{cy-uzun} Z")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" role="img" aria-label="ZerAn">
  <defs>
    <linearGradient id="za-yazi" x1="0" y1="200" x2="0" y2="400" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#F8E7A8"/>
      <stop offset=".38" stop-color="#E2B964"/>
      <stop offset=".62" stop-color="#C8973F"/>
      <stop offset=".8" stop-color="#F1D38A"/>
      <stop offset="1" stop-color="#9C7330"/>
    </linearGradient>
    <linearGradient id="za-cember" x1="0" y1="0" x2="600" y2="600" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#F6DE97"/>
      <stop offset=".3" stop-color="#C8963E"/>
      <stop offset=".55" stop-color="#F3D58C"/>
      <stop offset=".8" stop-color="#A97D33"/>
      <stop offset="1" stop-color="#E9C676"/>
    </linearGradient>
    <radialGradient id="za-zemin" cx=".5" cy=".42" r=".6">
      <stop offset="0" stop-color="#17130E"/>
      <stop offset="1" stop-color="#050403"/>
    </radialGradient>
    <radialGradient id="za-isik">
      <stop offset="0" stop-color="#FFF6D6" stop-opacity="1"/>
      <stop offset=".25" stop-color="#F5C96A" stop-opacity=".55"/>
      <stop offset="1" stop-color="#F5C96A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="za-kavis" x1="70" y1="0" x2="560" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#E7B95C" stop-opacity="0"/>
      <stop offset=".55" stop-color="#E7B95C" stop-opacity=".55"/>
      <stop offset="1" stop-color="#FFF1C4" stop-opacity="1"/>
    </linearGradient>
    <filter id="za-parlama" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <circle cx="300" cy="300" r="300" fill="url(#za-cember)"/>
  <circle cx="300" cy="300" r="286" fill="url(#za-zemin)"/>
  <circle cx="300" cy="300" r="286" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="2"/>
  <g fill="#F2CF7E">{''.join(noktalar)}</g>
  <path d="M76,438 C200,522 420,502 548,418" fill="none" stroke="url(#za-kavis)" stroke-width="3" stroke-linecap="round" filter="url(#za-parlama)"/>
  <path d="M120,456 C240,514 420,492 536,424" fill="none" stroke="url(#za-kavis)" stroke-width=".9" opacity=".6"/>
  <circle cx="540" cy="420" r="30" fill="url(#za-isik)"/>
  <path d="{yildiz(540,420,14,22,2)}" fill="#FFF6D8"/>
  <g fill="url(#za-yazi)" filter="url(#za-parlama)">
    {''.join(f'<path d="{p}"/>' for p in yollar)}
    <path d="{kuyruk}"/>
  </g>
  <circle cx="474" cy="160" r="40" fill="url(#za-isik)"/>
  <path d="{yildiz(474,160,62,4.5,3)}" fill="#FFF3CC"/>
  <path d="{yildiz(474,160,4.5,48,3)}" fill="#FFF3CC"/>
  <path d="{yildiz(474,160,14,3,2)}" fill="#FFF8E0" transform="rotate(45 474 160)"/>
  <circle cx="474" cy="160" r="7" fill="#FFFFFF"/>
  <circle cx="520" cy="178" r="2.6" fill="#F9DE97"/><circle cx="500" cy="200" r="1.8" fill="#F9DE97"/><circle cx="438" cy="104" r="1.6" fill="#F9DE97"/>
</svg>
'''
open(CIKTI, "w").write(svg)
# Şeffaf zeminli yazı sürümü (üst menü için): yalnız yazı, kuyruk ve parıltı
import re
defs = svg[svg.index("<defs>"):svg.index("</defs>")+7]
yazi = svg[svg.index('<g fill="url(#za-yazi)"'):svg.index("</g>", svg.index('<g fill="url(#za-yazi)"'))+4]
parilti = svg[svg.index('<circle cx="474" cy="160" r="40"'):svg.index("</svg>")]
yazi_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 100 540 330" role="img" aria-label="ZerAn">
  {defs}
  {yazi}
  {parilti}</svg>
'''
open(CIKTI.replace(".svg", "-yazi.svg"), "w").write(yazi_svg)
print("A sağ ayak", A_sag_ayak, "genişlik px", genislik * S)
