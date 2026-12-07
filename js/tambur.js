// Kullanıcı adının önündeki dönen tambur (index.html soru formu ve hakkimda.html İletişim).
// Platform adları yazıyla gösterilir; logo kullanılmaz (CLAUDE.md, İletişim).
// Yüz sayısı değişirse (ör. WhatsApp eklenince) açı ve yarıçap kendiliğinden hesaplanır; CSS'e dokunmak gerekmez.
// "Hareketi azalt" ayarı açık olan cihazlarda tambur dönmez, yalnızca ilk ad görünür.
// JavaScript kapalıysa da yalnızca ilk ad görünür.

(function () {
  'use strict';

  var BEKLEME = 1200; // bir addan ötekine geçiş aralığı (ms); dönüşün kendisi 0,4 sn (css/site.css .tambur--doner)

  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  Array.prototype.forEach.call(document.querySelectorAll('.tambur'), function (tambur) {
    var govde = tambur.querySelector('.tambur__govde');
    var yuzler = govde.querySelectorAll('.tambur__yuz');
    var adet = yuzler.length;
    if (adet < 2) return;

    var adim = 360 / adet;
    var yaricap = (tambur.clientHeight / 2) / Math.tan(Math.PI / adet);
    var sira = 0;

    Array.prototype.forEach.call(yuzler, function (yuz, i) {
      yuz.style.transform = 'rotateX(' + (-i * adim) + 'deg) translateZ(' + yaricap + 'px)';
    });

    function cevir() {
      govde.style.transform = 'translateZ(' + (-yaricap) + 'px) rotateX(' + (sira * adim) + 'deg)';
    }

    cevir();
    void govde.offsetHeight; // ilk konum geçişsiz yerleşsin
    tambur.classList.add('tambur--doner');

    setInterval(function () {
      if (document.hidden) return;
      sira += 1;
      cevir();
    }, BEKLEME);
  });
})();
