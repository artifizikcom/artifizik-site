// Kaydırmalı durak sayfası: haritalar/<harita>/durak-<kimlik>.html (ilki 12.12.2026, Hareket grafikleri Durak 2).
// Sahne ekrana sabitlenir; öğrenci aşağı kaydırdıkça zaman ilerler, yukarı kaydırınca geri sarar.
// Cihazda hareket azaltılmışsa ya da JavaScript kapalıysa sayfa, HTML'deki durağan son hâli ve bütün adımları gösterir.
// Stiller: css/site.css, "Kaydırmalı durak sayfası" bölümü.

(function () {
  'use strict';

  // Kaydırma zamanı ilerletir. Sahne bölümündeki ilerleme (0-1) beş adıma bölünür:
  // 1 başlangıç (t = 0), 2 zaman akar (t: 0 → 5 s, her saniye bir ölçüm), 3 noktalar birleşir,
  // 4 "yol düz, çizgi yükseliyor", 5 sıradaki durak. Hareket azaltılmışsa son hâl durağan gösterilir.
  const kok = document.documentElement;
  const sahne = document.getElementById('sahne');
  if (!sahne) return;
  const kart = document.getElementById('kart');
  const azalt = matchMedia('(prefers-reduced-motion: reduce)');
  const adimlar = [...sahne.querySelectorAll('.anlatim__adim')];
  const noktalar = [...sahne.querySelectorAll('.anlatim__noktalar span')];
  const araba = document.getElementById('araba');
  const izler = [...document.querySelectorAll('#izler circle')];
  const olcumler = [...document.querySelectorAll('#olcumler circle')];
  const halka = document.getElementById('halka');
  const kilT = document.getElementById('kilavuz-t');
  const kilX = document.getElementById('kilavuz-x');
  const cizgi = document.getElementById('cizgi');
  const cagrilar = [...document.querySelectorAll('.cagri')];
  const tDeger = document.getElementById('t-deger');
  const xDeger = document.getElementById('x-deger');
  const xHucreler = [...document.querySelectorAll('.tablo__x')];
  const hucreler = [...document.querySelectorAll('.tablo [data-k]')];
  const ipucu = document.getElementById('ipucu');
  const cumleler = [...document.querySelectorAll('[data-hareketli]')];
  cumleler.forEach(e => { e.dataset.durgun = e.textContent; });
  const cumle = hareketli => cumleler.forEach(e => { e.textContent = hareketli ? e.dataset.hareketli : e.dataset.durgun; });

  const HIZ = 10;                         // m/s, sabit
  const SON_T = 5;                        // s
  const SINIR = [0.12, 0.55, 0.70, 0.85]; // adımların başladığı ilerleme değerleri
  const yolX = x => 28 + 6 * x;           // yol çizimi: 1 m = 6 birim, O noktası 28'de
  const grafT = t => 52 + 50 * t;         // grafik: 1 s = 50 birim
  const grafX = x => 228 - x * 10 / 3;    // grafik: 10 m = 33,3 birim

  function durum(p) {
    const [a, b, c, d] = SINIR;
    if (p < a) return { adim: 0, t: 0, cizgi: 0 };
    if (p < b) return { adim: 1, t: SON_T * Math.min(1, (p - a) / ((b - a) * 0.92)), cizgi: 0 };
    if (p < c) return { adim: 2, t: SON_T, cizgi: Math.min(1, (p - b) / ((c - b) * 0.75)) };
    if (p < d) return { adim: 3, t: SON_T, cizgi: 1 };
    return { adim: 4, t: SON_T, cizgi: 1 };
  }

  function ciz(s, durgun) {
    const x = HIZ * s.t;
    const kayit = s.adim >= 1 ? Math.floor(s.t + 1e-6) : -1;  // ölçülen son saniye
    araba.setAttribute('transform', 'translate(' + yolX(x).toFixed(2) + ' 0)');
    izler.forEach((e, k) => { e.style.opacity = k <= kayit ? 1 : 0; });
    olcumler.forEach((e, k) => { e.style.opacity = k <= kayit ? 1 : 0; });

    const halkaVar = s.adim === 1;
    [halka, kilT, kilX].forEach(e => { e.style.opacity = halkaVar ? 1 : 0; });
    if (halkaVar) {
      const gx = grafT(s.t).toFixed(2), gy = grafX(x).toFixed(2);
      halka.setAttribute('cx', gx); halka.setAttribute('cy', gy);
      kilT.setAttribute('x1', gx); kilT.setAttribute('x2', gx); kilT.setAttribute('y1', gy);
      kilX.setAttribute('x1', gx); kilX.setAttribute('y1', gy); kilX.setAttribute('y2', gy);
    }

    cizgi.setAttribute('x2', (grafT(0) + (grafT(SON_T) - grafT(0)) * s.cizgi).toFixed(2));
    cizgi.setAttribute('y2', (grafX(0) + (grafX(HIZ * SON_T) - grafX(0)) * s.cizgi).toFixed(2));
    cizgi.style.opacity = s.cizgi > 0 ? 1 : 0;

    const vurgu = s.adim === 3 || durgun;
    cagrilar.forEach(e => { e.style.opacity = vurgu ? 1 : 0; });
    kart.classList.toggle('vurgulu', s.adim === 3);

    const tGoster = Math.floor(s.t * 10 + 1e-6) / 10;          // gösterilen t, 0,1 s adımlarla
    tDeger.textContent = tGoster.toFixed(1).replace('.', ','); // Türkçede ondalık virgül
    xDeger.textContent = String(Math.round(HIZ * tGoster));

    xHucreler.forEach((e, k) => { e.textContent = k <= kayit ? String(HIZ * k) : ''; });
    hucreler.forEach(e => { e.classList.toggle('yeni', s.adim === 1 && Number(e.dataset.k) === kayit); });

    adimlar.forEach((e, i) => { e.classList.toggle('etkin', i === s.adim); });
    noktalar.forEach((e, i) => { e.className = i < s.adim ? 'gecildi' : (i === s.adim ? 'simdi' : ''); });
    ipucu.style.opacity = s.adim === 0 ? 1 : 0;
  }

  function ilerleme() {
    const r = sahne.getBoundingClientRect();
    const boy = r.height - innerHeight;
    return boy > 0 ? Math.min(1, Math.max(0, -r.top / boy)) : 1;
  }

  let bekliyor = false;
  function guncelle() { bekliyor = false; ciz(durum(ilerleme()), false); }
  function iste() { if (!bekliyor) { bekliyor = true; requestAnimationFrame(guncelle); } }

  function ac() {
    kok.classList.add('kaydirma-aktif');
    cumle(true);
    addEventListener('scroll', iste, { passive: true });
    addEventListener('resize', iste);
    guncelle();
  }
  function kapat() {
    kok.classList.remove('kaydirma-aktif');
    cumle(false);
    removeEventListener('scroll', iste);
    removeEventListener('resize', iste);
    ciz({ adim: 4, t: SON_T, cizgi: 1 }, true);
  }

  // Klavyeyle görünmeyen bir adımdaki bağlantıya gelinirse sayfa o adıma kaydırılır.
  sahne.addEventListener('focusin', e => {
    if (!kok.classList.contains('kaydirma-aktif')) return;
    const a = e.target.closest('.anlatim__adim');
    if (!a || a.classList.contains('etkin')) return;
    const hedef = [0.02].concat(SINIR.map(v => v + 0.02))[adimlar.indexOf(a)];
    const r = sahne.getBoundingClientRect();
    scrollTo({ top: scrollY + r.top + hedef * (r.height - innerHeight), behavior: 'instant' });
  });

  if (azalt.matches) kapat(); else ac();
  const degisti = () => { if (azalt.matches) kapat(); else ac(); };
  if (azalt.addEventListener) azalt.addEventListener('change', degisti);
  else if (azalt.addListener) azalt.addListener(degisti); // eski Safari
})();
