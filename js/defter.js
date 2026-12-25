/* Ana sayfadaki defter: sayfalar kaydırdıkça bükülerek döner, geri kaydırınca geri çevrilir.
   Kaydırmayı kilitlemez; kaydırma yarıda durursa havadaki sayfa yakın olduğu yana iner.
   "Hareketi azalt" açıkken, çok alçak ekranda ya da betik çalışmazken sayfalar düz durur (css/defter.css). */
(function () {
  // Eski adresler: artifizik.com/#s9 ve #s10 haritaları artık sınıf defterlerinde.
  var eski = { '#s9': '/9/', '#s10': '/10/' }[location.hash];
  if (eski) { location.replace(eski); return; }

  var durgun = matchMedia('(prefers-reduced-motion: reduce), (max-height: 479px)');
  var dar = matchMedia('(max-width: 760px)');
  var sinirla = function (x) { return Math.min(1, Math.max(0, x)); };
  var yumusat = function (x) { x = sinirla(x); return x * x * (3 - 2 * x); };
  function ekle(ust, sinif) { var d = document.createElement('div'); d.className = sinif; ust.appendChild(d); return d; }

  document.querySelectorAll('.cevir').forEach(function (bolum) {
    var kitap = bolum.querySelector('.kitap');
    var sahne = bolum.querySelector('.sahne');
    var yol = bolum.querySelector('.yol');
    var yapraklar = [].slice.call(bolum.querySelectorAll('.yaprak')).map(function (y) {
      return { on: y.querySelector('.on'), arka: y.querySelector('.arka') };
    });
    var n = yapraklar.length - 1;          // dönen yaprak sayısı; sonuncusu sabit
    var karton = [ekle(kitap, 'karton'), ekle(kitap, 'karton karton--sol')];
    var blok = [ekle(kitap, 'blok'), ekle(kitap, 'blok blok--sol')];
    var dusen = [ekle(kitap, 'dusen'), ekle(kitap, 'dusen dusen--sol')];
    karton.concat(blok, dusen).forEach(function (d) { d.setAttribute('aria-hidden', 'true'); });

    var P = 2400;                          // bakış uzaklığı (px)
    var S = 0;                             // sayfa genişliği (px)
    var hedef = 0, simdi = null;           // çevrilen yaprak sayısı: istenen ve ekrandaki
    var sonKaydirma = 0, sonKare = 0, calisiyor = false, canli = false;

    // Dönen yaprağın şeritleri, ilk gerektiğinde kurulur.
    function kivrimKur(i) {
      var y = yapraklar[i];
      if (y.kivrim) return y.kivrim;
      var kapak = i === 0, N = kapak ? 1 : dar.matches ? 10 : 14;
      var k = document.createElement('div');
      k.className = 'kivrim' + (kapak ? ' kivrim--kapak' : '');
      k.setAttribute('aria-hidden', 'true'); k.inert = true;
      k.style.setProperty('--N', N);
      y.seritler = [];
      for (var j = 0; j < N; j++) {
        var s = ekle(k, 'serit');
        [[y.on, -j], [y.arka, -(N - 1 - j)]].forEach(function (c) {
          var kopya = c[0].cloneNode(true);
          kopya.classList.remove('gorunur');
          kopya.style.setProperty('--x', 'calc(var(--s)/' + N + '*' + c[1] + ')');
          ekle(s, '').appendChild(kopya);
        });
        y.seritler.push(s);
      }
      kitap.appendChild(k);
      return (y.kivrim = k);
    }

    // t: 0 sağda düz, 1 solda düz. Dış kenar önce kalkar, sırta yakın kısım arkadan gelir.
    function bukumCiz(i, t) {
      kivrimKur(i);
      var ser = yapraklar[i].seritler, N = ser.length, w = S / N, x = 0, z = 0, gec = .55, top = 0, isik = [];
      for (var j = 0; j < N; j++) {
        var uzak = N === 1 ? 1 : (j + .5) / N;
        var a = Math.PI * (N === 1 ? yumusat(t) : yumusat(t * (1 + gec) - gec * (1 - uzak)));
        // Hangi yüzün göründüğü ve hangi şeridin üstte olduğu burada hesaplanır; tarayıcının 3B sıralamasına bırakılmaz.
        var x2 = x + w * Math.cos(a), z2 = z + w * Math.sin(a);
        ser[j].classList.toggle('serit--ters', x2 / (P - z2) < x / (P - z));
        ser[j].style.zIndex = Math.round(z + z2);
        ser[j].style.transform = 'perspective(' + P + 'px) translate3d(' + x.toFixed(2) + 'px,0,' + z.toFixed(2) + 'px) rotateY(' + (-a * 180 / Math.PI).toFixed(2) + 'deg)';
        isik.push(Math.sin(a) * .15);
        x = x2; z = z2; top += Math.sin(a) / N;
      }
      // Kavisin gölgesi şeritten şeride kesintisiz geçsin diye kenarlarda komşuların ortalaması alınır.
      ser.forEach(function (e, j) {
        e.style.setProperty('--g0', ((isik[j] + isik[Math.max(0, j - 1)]) / 2).toFixed(3));
        e.style.setProperty('--g1', ((isik[j] + isik[Math.min(N - 1, j + 1)]) / 2).toFixed(3));
      });
      // Gölge: yaprak hangi yandaysa oradaki sayfaya, yaprağın ucuna kadar düşer.
      var sag = sinirla(x / S), sol = sinirla(-x / S);
      dusen[0].style.setProperty('--en', Math.min(1.35, sag + .12 + top * .25).toFixed(3));
      dusen[1].style.setProperty('--en', Math.min(1.35, sol + .12 + top * .25).toFixed(3));
      dusen[0].style.opacity = (Math.min(1, top * 1.6) * (.25 + .75 * sag)).toFixed(3);
      dusen[1].style.opacity = i === 0 ? 0 : (Math.min(1, top * 1.6) * (.15 + .85 * sol)).toFixed(3);
      return x;
    }

    function ciz() {
      var tam = Math.min(n, Math.floor(simdi + 1e-4)), t = simdi - tam;
      var donen = t > .002 && tam < n ? tam : -1;   // havadaki yaprak
      var sagda = donen < 0 ? tam : tam + 1;        // sağda açık duran sayfanın yaprağı
      yapraklar.forEach(function (y, i) {
        var a = i === sagda, b = i === tam - 1;
        y.on.classList.toggle('gorunur', a); y.on.inert = !a;
        if (y.arka) { y.arka.classList.toggle('gorunur', b); y.arka.inert = !b || dar.matches; }
        if (y.kivrim && i !== donen) y.kivrim.classList.remove('kivrim--acik');
      });
      if (donen >= 0) { bukumCiz(donen, t); yapraklar[donen].kivrim.classList.add('kivrim--acik'); }
      else { dusen[0].style.opacity = dusen[1].style.opacity = 0; }
      karton[1].style.visibility = blok[1].style.visibility = tam > 0 ? 'visible' : 'hidden';
      blok[0].style.setProperty('--kal', (6 - 3 * simdi / n).toFixed(1) + 'px');
      blok[1].style.setProperty('--kal', (2 + 4 * simdi / n).toFixed(1) + 'px');
      // Kapalı defter ortada durur, kapak açıldıkça çift sayfa ortalanır.
      kitap.style.transform = dar.matches ? '' : 'translateX(' + (-S / 2 * (1 - yumusat(simdi))).toFixed(2) + 'px)';
    }

    function oku() {
      var o = sinirla(-yol.getBoundingClientRect().top / (yol.offsetHeight - sahne.offsetHeight)) * n;
      var i = Math.min(n - 1, Math.floor(o));
      hedef = i + sinirla((o - i - .15) / .7);
    }
    function kare(an) {
      if (!canli || !bolum.isConnected) { calisiyor = false; return; }
      var gecen = Math.min(50, an - sonKare || 16); sonKare = an;
      var bekledi = an - sonKaydirma > 180;
      var h = bekledi ? Math.round(hedef) : hedef;  // kaydırma durduysa sayfa bir yana iner
      simdi += (h - simdi) * (1 - Math.exp(-gecen / (bekledi ? 170 : 90)));
      if (Math.abs(h - simdi) < .002) simdi = h;
      ciz();
      if (simdi === h && bekledi) { calisiyor = false; return; }
      requestAnimationFrame(kare);
    }
    function kaydi() {
      if (!canli) return;
      sonKaydirma = performance.now(); oku();
      if (!calisiyor) { calisiyor = true; sonKare = 0; requestAnimationFrame(kare); }
    }
    function olc() {
      if (!canli) return;
      var gen = document.documentElement.clientWidth, yuk = sahne.offsetHeight;
      S = Math.floor(dar.matches ? Math.min(gen - 44, yuk * .57) : Math.min(gen * .43, 500, yuk * .59));
      kitap.style.setProperty('--s', S + 'px');
      kaydi();
    }
    // Yaprakları sayfa açıldıktan sonra tek tek hazırlar; ilk çevirişte takılma olmasın.
    function onceden(i) {
      if (i < n) setTimeout(function () { if (canli && bolum.isConnected) { kivrimKur(i); onceden(i + 1); } }, 250);
    }
    function kur() {
      yapraklar.forEach(function (y) { if (y.kivrim) { y.kivrim.remove(); y.kivrim = null; } });
      canli = !durgun.matches;
      bolum.classList.toggle('cevir--canli', canli);
      if (canli) { olc(); oku(); simdi = Math.round(hedef); ciz(); onceden(0); return; }
      kitap.style.transform = '';
      yapraklar.forEach(function (y) { y.on.inert = false; if (y.arka) y.arka.inert = false; });
    }
    addEventListener('scroll', kaydi, { passive: true });
    addEventListener('resize', olc);
    [durgun, dar].forEach(function (m) { if (m.addEventListener) m.addEventListener('change', kur); });
    kur();
  });
})();
