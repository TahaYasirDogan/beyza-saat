/* Beyza Saat — ana sayfa davranışları */
(() => {
  "use strict";

  const azHareket = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Butikte canlı İstanbul saati ---------- */
  const canliEl = document.querySelector("[data-istanbul]");
  if (canliEl) {
    const bicim = new Intl.DateTimeFormat("tr-TR", { timeZone: "Europe/Istanbul", hour: "2-digit", minute: "2-digit" });
    const guncelle = () => { canliEl.textContent = bicim.format(new Date()); };
    guncelle(); setInterval(guncelle, 15000);
  }

  /* ---------- Üst menü ---------- */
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
})();
