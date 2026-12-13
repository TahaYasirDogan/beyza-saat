#!/usr/bin/env bash
# Logo görsellerinden şeffaf PNG ve boyut setini üretir.
#   yazi: siyah zeminli yazı görseli -> siyah şeffaflığa çevrilir (parıltı ve haleler korunur)
#   rozet: beyaz zemin üstünde yuvarlak rozet -> daire dışı şeffaf
# Kullanım: araclar/logo_seffaf.sh <yazi.png> <rozet.png> <hedef_klasor>
set -euo pipefail
YAZI="$1"; ROZET="$2"; HEDEF="$3"
mkdir -p "$HEDEF"
G=$(mktemp -d)

# --- Yazı: siyah -> şeffaf ---
# alfa = en parlak kanal (küçük siyah eşiği ile), renk = renk / alfa (ters ön-çarpım)
magick "$YAZI" -alpha off \
  \( +clone -colorspace sRGB -separate -evaluate-sequence max \
     -level 3%,100% \) \
  -compose CopyOpacity -composite "$G/yazi-a.png"
magick "$G/yazi-a.png" -channel RGB -fx "u.a>0.004 ? min(1,u/u.a) : 0" +channel \
  -trim +repage -bordercolor none -border 2% "$HEDEF/zeran-logo-yazi.png"

# --- Rozet: daire dışı -> şeffaf ---
magick "$ROZET" -fuzz 12% -trim +repage "$G/rozet-kirp.png"
W=$(magick identify -format "%w" "$G/rozet-kirp.png"); H=$(magick identify -format "%h" "$G/rozet-kirp.png")
S=$(( W > H ? W : H ))
magick "$G/rozet-kirp.png" -background white -gravity center -extent ${S}x${S} "$G/rozet-kare.png"
R=$(( S / 2 - 2 ))
magick -size ${S}x${S} xc:black -fill white -draw "circle $((S/2)),$((S/2)) $((S/2)),$((S/2 - R))" "$G/maske.png"
magick "$G/rozet-kare.png" "$G/maske.png" -alpha off -compose CopyOpacity -composite "$HEDEF/zeran-logo.png"

# --- Boyut seti ---
for n in 1024 512 256 180 64 32; do
  magick "$HEDEF/zeran-logo.png" -filter Lanczos -resize ${n}x${n} -strip "$HEDEF/zeran-logo-$n.png"
done
magick "$HEDEF/zeran-logo-yazi.png" -filter Lanczos -resize x240 -strip "$HEDEF/zeran-logo-yazi-240.png"
magick "$HEDEF/zeran-logo-yazi.png" -filter Lanczos -resize x480 -strip "$HEDEF/zeran-logo-yazi-480.png"
magick "$HEDEF/zeran-logo-32.png" "$HEDEF/zeran-logo-64.png" "$HEDEF/favicon.ico"
rm -rf "$G"
ls -la "$HEDEF"
