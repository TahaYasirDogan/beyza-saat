# Zeran Saat — Marka Kimliği

> 13.12.2026: Marka adı Beyza → **Zeran** olarak değiştirildi. Zeran gerçek bir işletmedir (Instagram @zeran.co): Samsun İlkadım, Namık Kemal Sk., 0546 138 49 55. Kuyumcu ve saat mağazası: naturel ve CVD pırlanta, mozanit, gümüş, zincir, kadın-erkek saat (Seiko, Bulova, G-Shock). Slogan: **"Zaman zarafetle parlar."** Site sahibin izniyle yapılıyor. Logo: Instagram profil fotoğrafı Codex (OpenAI görsel modeli) ile birebir yüksek çözünürlükte yeniden üretildi (assets/logo/kaynak: rozet 1024, yazı 1536x1024 siyah zemin). araclar/logo_seffaf.sh siyahı şeffaflığa çevirir ve boyut setini üretir: zeran-logo-{1024,512,256,180,64}.png (rozet), zeran-logo-yazi*.png (şeffaf yazı, üst menü), favicon.ico. Elle SVG çizimi denendi, kullanıcı beğenmedi. Palete logodan altın eklendi: --altin #CFA757, --altin-acik #E9D89A, --altin-koyu #97763B. Altın koyu zeminlerde vurgu (logo, hero italik, etiket çizgileri, altbilgi); açık zeminde yalnız ikon/çizgi (altin-koyu). Lâl ikinci vurgu olarak sürüyor. Sitede yalnız işletmenin kendi söylediği bilgiler yer alır; atölye/üretim/kalibre gibi uydurma iddia yazılmaz.

## 1. Referans site ve neden

İncelenen siteler (13.12.2026): Patek Philippe, Vacheron Constantin, A. Lange & Söhne.

| Site | Gözlem |
|---|---|
| Patek Philippe | Beyaz zemin, koyu gri metin (#2E2E33), altın/kum vurgu (#8C7A66). Başlıklar ince (300) büyük harf sans-serif, gövde Lora serif. Ana sayfada 3 video. |
| A. Lange & Söhne | Neredeyse siyah-beyaz, özel serif başlık + Univers. Çok sade, soğuk. |
| **Vacheron Constantin** | **Sıcak fildişi zemin (#FFFDFB), koyu kahve (#412C17), bronz (#776251).** Başlıklar serif (Prelo), gövde grotesk (Söhne). Etiketler 12px, büyük harf, 2.4px harf aralığı. Tam ekran ürün videosu, sonra miras → zanaat → sanat → butik → hizmet sırası. |

**Seçilen referans: Vacheron Constantin.** En sıcak ve en "maison" hissi veren dil o. Yapıyı ve tonu alıyoruz; yazı tiplerini, metinleri ve görselleri almıyoruz.

## 1b. İkinci tur (13.12.2026): krem palet bırakıldı

Kullanıcı krem/fildişi istemedi. Renk açısından ek olarak bakılan siteler: H. Moser & Cie (siyah-beyaz, Inter, altın-kahve vurgu), Audemars Piguet (siyah-beyaz, Helvetica, küçük petrol yeşili vurgu). Sonuç: üst segment siteler ya siyah-beyaz ya sıcak krem. Zeran ikisinden de ayrışmak için **koyu lâl (garnet)** rengini marka rengi yapar; bu renk incelenen sitelerin hiçbirinde yok ve hero videosundaki saatin saniye ibresinden geliyor.

## 2. Marka fikri

**"Zamanın en saf hâli."** Bembeyaz kadran + tek bir lâl saniye ibresi markanın imzasıdır. Gösterişsiz lüks: az ama kusursuz.

Ses tonu: sakin, kısa cümleler, abartı yok.

## 3. Logo

`assets/logo/zeran-logo.svg`, `assets/logo/zeran-monogram.svg`

- **Monogram:** ince kasa çemberi, içinde Bodoni **Z**, saat 12 konumunda lâl elmas (kurma kolu / 12 indeksi).
- **Yazı:** `ZERAN` Bodoni Moda 500, geniş harf aralığı (0.3em).
- **Alt satır:** `SAAT` Jost, iki yanında ince lâl çizgi.
- Koyu zeminde platin, açık zeminde mürekkep.

## 4. Renkler

| Ad | Hex | Kullanım |
|---|---|---|
| Mürekkep | `#0C0E11` | Hero, menü, zanaat, butik, altbilgi |
| Antrasit | `#181C21` | İkincil koyu |
| Platin | `#ECEEF0` | Ana açık zemin (soğuk, krem değil) |
| Sis | `#DCE0E4` | İkincil açık bant |
| Çelik | `#4A525A` | Açık zeminde gövde metni |
| Gümüş | `#8E979F` | Koyu zeminde ikincil metin |
| **Lâl** | `#6E1423` | Marka rengi: duyuru şeridi, öne çıkan model bandı, düğme, vurgu |
| Lâl açık | `#E9C9CF` | Koyu zeminde italik vurgu |
| Lâl parlak | `#B0283D` | İnce çizgiler, küçük işaretler |

## 5. Tipografi

- **Başlık:** Bodoni Moda 400/500, italik vurgularla; sıkı harf aralığı (-0.02em).
- **Gövde ve arayüz:** Jost 300/400.
- **Etiket:** Jost 400, 11px, BÜYÜK HARF, 0.26em aralık, önünde 28px lâl çizgi.
- Yazı tipleri yerelde (`assets/fonts`), SIL Open Font License.

## 6. Görsel dil

- Hero: yalnızca saatin dışı (kadran, ibre, kasa); mekanizma yok.
- Ürün fotoğrafları: logosu görünmeyen gerçek saat fotoğrafları (Pexels). Başka marka logosu görünen fotoğraf kullanılmaz. Kendi ürün çekimleri gelince değiştirilecek.
- Zanaat bölümünde makro mekanizma fotoğrafları; atölye ve maison görselleri siyah-beyaz.
- Köşe yuvarlatma yok, ince 1px çizgiler, bol boşluk. Hareket yavaş; `prefers-reduced-motion` desteklenir.

## 7. Görsel kaynakları

Ayrıntı: `KAYNAKLAR.md`.
