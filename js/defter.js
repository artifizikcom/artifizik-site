/* Ana sayfadaki defter: sayfalar kaydırma konumuna göre döner, geri kaydırınca geri çevrilir.
   Kaydırmayı kilitlemez. "Hareketi azalt" açıkken, çok alçak ekranda ya da betik çalışmazken
   sayfalar düz durur (css/defter.css). */
(function () {
  // Eski adresler: artifizik.com/#s9 ve #s10 haritaları artık sınıf defterlerinde.
  var eski = { '#s9': '/9/', '#s10': '/10/' }[location.hash];
  if (eski) { location.replace(eski); return; }

  var durgun = matchMedia('(prefers-reduced-motion: reduce), (max-height: 479px)');
  var dar = matchMedia('(max-width: 760px)');
  document.querySelectorAll('.cevir').forEach(function (bolum) {
    var kitap = bolum.querySelector('.kitap');
    var sahne = bolum.querySelector('.sahne');
    var yapraklar = [].slice.call(bolum.querySelectorAll('.yaprak'));
    var n = yapraklar.length - 1;          // dönen yaprak sayısı; sonuncusu sabit
    var bekliyor = false;

    function ciz() {
      bekliyor = false;
      if (!bolum.classList.contains('cevir--canli')) return;
      var yol = sahne.parentNode.offsetHeight - sahne.offsetHeight;
      var oran = Math.min(1, Math.max(0, -bolum.getBoundingClientRect().top / yol));
      var donen = 0;
      var acilar = yapraklar.map(function (y, i) {
        if (i === n) return 0;
        var t = Math.min(1, Math.max(0, (oran * n - i - .2) / .6));   // sayfa, turunun ortasındaki %60'ta döner
        t = t * t * (3 - 2 * t);
        if (t > .5) donen = i + 1;
        return t;
      });
      yapraklar.forEach(function (y, i) {
        var t = acilar[i], cevrildi = t > .5;
        var on = y.querySelector('.on'), arka = y.querySelector('.arka');
        y.style.transform = t ? 'perspective(2600px) rotateY(' + (-180 * t).toFixed(2) + 'deg)' : 'none';
        y.style.zIndex = i === n ? 0 : cevrildi ? i + 1 : n - i;
        // Yalnız üstteki sayfalar ve hemen altındakiler çizilir.
        y.style.visibility = (cevrildi ? (i === 0 || i >= donen - 2) && !(dar.matches && t === 1) : i === n || i <= donen + 1) ? 'visible' : 'hidden';
        y.style.setProperty('--golge', (Math.sin(Math.PI * t) * .14).toFixed(3));
        on.style.visibility = cevrildi ? 'hidden' : 'inherit';
        on.inert = i !== donen;
        if (arka) { arka.style.visibility = cevrildi ? 'inherit' : 'hidden'; arka.inert = i !== donen - 1 || dar.matches; }
      });
      bolum.classList.toggle('cevir--acik', acilar[0] > 0);
      // Kapalı defter ortada durur, kapak açıldıkça çift sayfa ortalanır.
      kitap.style.transform = dar.matches ? 'none' : 'translateX(' + (-25 * (1 - acilar[0])).toFixed(2) + '%)';
    }
    function iste() { if (!bekliyor) { bekliyor = true; requestAnimationFrame(ciz); } }
    function kur() {
      var canli = !durgun.matches;
      bolum.classList.toggle('cevir--canli', canli);
      if (canli) { iste(); return; }
      kitap.style.transform = '';
      yapraklar.forEach(function (y) {
        y.removeAttribute('style');
        y.querySelectorAll('.yuz').forEach(function (f) { f.style.visibility = ''; f.inert = false; });
      });
    }
    addEventListener('scroll', iste, { passive: true });
    addEventListener('resize', iste);
    if (durgun.addEventListener) durgun.addEventListener('change', kur);
    kur();
  });
})();
