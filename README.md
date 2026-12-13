# Beyza Saat — web sitesi

Üst segment saat markası Beyza Saat'in sitesi. Şu an yalnızca ana sayfa var.

- `index.html` — ana sayfa
- `css/style.css` — tüm stiller (renk/yazı değişkenleri en üstte)
- `js/main.js` — menü, animasyonlar, canlı saat, sepet (tarayıcıda saklanır)
- `assets/` — yazı tipleri, logo, görseller, hero videosu
- `MARKA.md` — marka kimliği kılavuzu
- `KAYNAKLAR.md` — görsel lisansları (CC BY / BY-SA atıf zorunlu; altbilgide de var)

Yerelde açmak için:

```
cd ~/Projects/beyza-saat && python3 -m http.server 8743
```

Sonra tarayıcıda http://127.0.0.1:8743 adresine gidin.

Not: Sepet yalnız ön yüzde çalışır (localStorage); ödeme/ürün sayfası henüz yok. Fiyatlar örnektir. Bağlantılar (#) ve bülten formu şimdilik yalnızca arayüz.
