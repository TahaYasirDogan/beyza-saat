/* Zeran Saat — ana sayfa davranışları */
(() => {
  "use strict";

  const azHareket = matchMedia("(prefers-reduced-motion: reduce)").matches;


  /* ---------- Sayfa içi bağlantılar: adrese #bolum yazma, açılışta en üstten başla ---------- */
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  if (location.hash) {
    history.replaceState(null, "", location.pathname + location.search);
    scrollTo(0, 0);
  }
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="#"]');
    if (!a || a.classList.contains("skip")) return;
    const id = a.getAttribute("href").slice(1);
    e.preventDefault();
    if (!id) { scrollTo({ top: 0, behavior: azHareket ? "auto" : "smooth" }); return; }
    const hedef = document.getElementById(id);
    if (hedef) hedef.scrollIntoView({ behavior: azHareket ? "auto" : "smooth" });
  });

  /* ---------- Butikte canlı saat (Samsun, Türkiye saati) ---------- */
  const canliEl = document.querySelector("[data-saat-canli]");
  if (canliEl) {
    const bicim = new Intl.DateTimeFormat("tr-TR", { timeZone: "Europe/Istanbul", hour: "2-digit", minute: "2-digit" });
    const guncelle = () => { canliEl.textContent = bicim.format(new Date()); };
    guncelle(); setInterval(guncelle, 15000);
  }

  /* ---------- Üst menü ---------- */
  /* Kırmızı şeridin gerçek yüksekliği: hero ekrana tam sığsın, üst menü şeridin altında başlasın */
  const duyuruEl = document.querySelector(".duyuru");
  const duyuruOlc = () => document.documentElement.style.setProperty("--duyuru-h", (duyuruEl ? duyuruEl.offsetHeight : 0) + "px");
  duyuruOlc();
  addEventListener("resize", duyuruOlc);

  const ust = document.querySelector(".ust");
  const hero = document.querySelector(".hero");
  const kaydir = () => ust.classList.toggle("dolu", scrollY > (hero ? hero.offsetHeight - 120 : 40));
  addEventListener("scroll", kaydir, { passive: true });
  kaydir();

  /* ---------- Hero girişi ---------- */
  requestAnimationFrame(() => setTimeout(() => hero && hero.classList.add("hazir"), 120));

  /* ---------- Video oynat / durdur ---------- */
  const video = document.querySelector(".hero video");
  const vBtn = document.querySelector(".video-kontrol");
  if (video && vBtn) {
    if (azHareket) { video.pause(); video.removeAttribute("autoplay"); }
    const ikon = () => {
      vBtn.innerHTML = video.paused
        ? '<svg viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z"/></svg>'
        : '<svg viewBox="0 0 12 12"><rect x="2" y="1" width="3" height="10"/><rect x="7" y="1" width="3" height="10"/></svg>';
      vBtn.setAttribute("aria-label", video.paused ? "Videoyu oynat" : "Videoyu durdur");
    };
    vBtn.addEventListener("click", () => { video.paused ? video.play() : video.pause(); });
    video.addEventListener("play", ikon); video.addEventListener("pause", ikon);
    ikon();
  }

  /* ---------- Belirme ---------- */
  const gozcu = new IntersectionObserver(girdiler => {
    girdiler.forEach(g => { if (g.isIntersecting) { g.target.classList.add("gorundu"); gozcu.unobserve(g.target); } });
  }, { threshold: .12, rootMargin: "0px 0px -6% 0px" });
  document.querySelectorAll(".belir").forEach(el => gozcu.observe(el));

  /* ---------- Sayaçlar ---------- */
  const sayGozcu = new IntersectionObserver(girdiler => {
    girdiler.forEach(g => {
      if (!g.isIntersecting) return;
      const el = g.target, hedef = +el.dataset.say, t0 = performance.now(), sure = 1800;
      const adim = t => {
        const k = Math.min(1, (t - t0) / sure), e = 1 - Math.pow(1 - k, 4);
        el.textContent = Math.round(hedef * e).toLocaleString("tr-TR");
        if (k < 1) requestAnimationFrame(adim);
      };
      azHareket ? (el.textContent = hedef.toLocaleString("tr-TR")) : requestAnimationFrame(adim);
      sayGozcu.unobserve(el);
    });
  }, { threshold: .6 });
  document.querySelectorAll("[data-say]").forEach(el => sayGozcu.observe(el));

  /* ---------- Paralaks (atölye) ---------- */
  const para = document.querySelector(".atolye img");
  if (para && !azHareket) {
    const p = () => {
      const r = para.parentElement.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) {
        const k = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
        para.style.transform = `translateY(${(k * -6).toFixed(2)}%)`;
      }
    };
    addEventListener("scroll", p, { passive: true }); p();
  }

  /* ---------- Mobil menü ---------- */
  const panel = document.querySelector(".panel");
  document.querySelector(".menu-ac")?.addEventListener("click", () => { panel.classList.add("acik"); panel.querySelector("a").focus(); });
  panel?.querySelectorAll(".kapat, a").forEach(a => a.addEventListener("click", () => panel.classList.remove("acik")));
  addEventListener("keydown", e => { if (e.key === "Escape") panel?.classList.remove("acik"); });

  /* ---------- Bülten (prototip: yalnız arayüz) ---------- */
  const form = document.querySelector(".bulten form");
  form?.addEventListener("submit", e => {
    e.preventDefault();
    form.style.display = "none";
    document.querySelector(".bulten .tesekkur").style.display = "block";
  });

  /* ---------- Sepet (ön yüz; ödeme sayfası henüz yok) ---------- */
  const tl = n => n.toLocaleString("tr-TR") + " TL";
  const ANAHTAR = "zeran-sepet";
  let sepet = [];
  try { sepet = JSON.parse(localStorage.getItem(ANAHTAR) || "[]"); if (!Array.isArray(sepet)) sepet = []; } catch (e) { sepet = []; }
  const kaydet = () => { try { localStorage.setItem(ANAHTAR, JSON.stringify(sepet)); } catch (e) {} };

  const sepetEl = document.querySelector(".sepet");
  const ortEl = document.querySelector(".sepet-ort");
  const listeEl = document.querySelector(".sepet-liste");
  const sayEl = document.querySelector(".sepet-say");
  const cantaBtn = document.querySelector(".canta");
  const bildirimEl = document.querySelector(".bildirim");
  const kac = () => sepet.reduce((t, u) => t + u.adet, 0);

  function ciz() {
    const adet = kac(), toplam = sepet.reduce((t, u) => t + u.adet * u.fiyat, 0);
    sayEl.hidden = adet === 0; sayEl.textContent = adet;
    sepetEl.classList.toggle("bos", adet === 0);
    sepetEl.querySelector(".sepet-adet").textContent = adet ? `(${adet})` : "";
    sepetEl.querySelector(".sepet-ara").textContent = tl(toplam);
    sepetEl.querySelector(".sepet-toplam").textContent = tl(toplam);
    listeEl.textContent = "";
    sepet.forEach(u => {
      const li = document.createElement("li");
      li.innerHTML = `<img alt=""><div><h3></h3><div class="birim"></div>
        <div class="adet"><button data-islem="eksi" aria-label="Bir azalt">−</button><output></output><button data-islem="arti" aria-label="Bir artır">+</button></div>
        <div><button class="sil" data-islem="sil">Kaldır</button></div></div><div class="tutar"></div>`;
      li.querySelector("img").src = u.img;
      li.querySelector("h3").textContent = u.ad;
      li.querySelector(".birim").textContent = tl(u.fiyat);
      li.querySelector("output").textContent = u.adet;
      li.querySelector(".tutar").textContent = tl(u.adet * u.fiyat);
      li.dataset.id = u.id;
      listeEl.appendChild(li);
    });
  }

  function sepetiAc() {
    bildirimEl.classList.remove("goster");
    ortEl.hidden = false; requestAnimationFrame(() => ortEl.classList.add("acik"));
    sepetEl.classList.add("acik"); sepetEl.setAttribute("aria-hidden", "false");
    cantaBtn.setAttribute("aria-expanded", "true");
    sepetEl.querySelector(".sepet-kapat").focus();
  }
  function sepetiKapat() {
    ortEl.classList.remove("acik"); setTimeout(() => { ortEl.hidden = true; }, 500);
    sepetEl.classList.remove("acik"); sepetEl.setAttribute("aria-hidden", "true");
    cantaBtn.setAttribute("aria-expanded", "false");
  }
  let bildirimZaman;
  function bildir(m) {
    bildirimEl.textContent = m; bildirimEl.classList.add("goster");
    clearTimeout(bildirimZaman); bildirimZaman = setTimeout(() => bildirimEl.classList.remove("goster"), 2600);
  }

  document.querySelectorAll(".sepete").forEach(btn => btn.addEventListener("click", () => {
    const d = btn.dataset, var_ = sepet.find(u => u.id === d.id);
    if (var_) var_.adet++; else sepet.push({ id: d.id, ad: d.ad, fiyat: +d.fiyat, img: d.img, adet: 1 });
    kaydet(); ciz();
    sayEl.classList.remove("zipla"); void sayEl.offsetWidth; sayEl.classList.add("zipla");
    const yazi = btn.querySelector("span") || btn, eski = yazi.textContent;
    btn.classList.add("eklendi"); yazi.textContent = "Sepete eklendi";
    setTimeout(() => { btn.classList.remove("eklendi"); yazi.textContent = eski; }, 1800);
    bildir(`${d.ad} sepetinize eklendi.`);
  }));

  listeEl.addEventListener("click", e => {
    const b = e.target.closest("[data-islem]"); if (!b) return;
    const id = b.closest("li").dataset.id, u = sepet.find(x => x.id === id); if (!u) return;
    if (b.dataset.islem === "arti") u.adet++;
    else if (b.dataset.islem === "eksi") u.adet = Math.max(1, u.adet - 1);
    else sepet = sepet.filter(x => x.id !== id);
    kaydet(); ciz();
  });

  cantaBtn.addEventListener("click", sepetiAc);
  sepetEl.querySelector(".sepet-kapat").addEventListener("click", sepetiKapat);
  ortEl.addEventListener("click", sepetiKapat);
  sepetEl.querySelector(".sepet-bos a").addEventListener("click", sepetiKapat);
  addEventListener("keydown", e => { if (e.key === "Escape" && sepetEl.classList.contains("acik")) sepetiKapat(); });
  sepetEl.querySelector(".sepet-odeme").addEventListener("click", () => { sepetEl.querySelector(".sepet-not").hidden = false; });
  ciz();
})();
