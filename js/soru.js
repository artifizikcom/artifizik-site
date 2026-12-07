// "Takıldığın yeri sor" formu.
// GitHub Pages form verisi alamadığı için mesaj bir sunucuya gitmez: "Soruyu kopyala",
// soruyu hazır bir metin olarak öğrencinin panosuna kopyalar; öğrenci metni formun altındaki
// hesaplardan birine yapıştırıp gönderir. Formda e-posta yok (07.12.2026, CLAUDE.md).
// Durak listesi haritalar/*.js veri dosyalarından doldurulur.

(function () {
  'use strict';

  var form = document.getElementById('soru');
  if (!form) return;

  var secim = form.querySelector('#durak');
  var durum = form.querySelector('#soru-durum');
  var digerSecenek = secim.querySelector('option[value="diger"]');

  (window.HARITALAR || []).forEach(function (harita) {
    harita.duraklar.forEach(function (durak) {
      var secenek = document.createElement('option');
      secenek.value = harita.kimlik + '/' + durak.kimlik;
      secenek.textContent =
        harita.ad + ' · ' +
        (durak.hat === 'ileri' ? 'İleri durak' : 'Durak ' + durak.no) + ' · ' +
        durak.kisa;
      secim.insertBefore(secenek, digerSecenek);
    });
  });

  secim.selectedIndex = 0;

  // Durak sayfasındaki "Takıldın mı? Soru sor" bağlantısı ?durak=harita/durak ile gelir.
  var gelen = new URLSearchParams(window.location.search).get('durak');
  if (gelen && secim.querySelector('option[value="' + CSS.escape(gelen) + '"]')) {
    secim.value = gelen;
  }

  form.addEventListener('submit', function (olay) {
    olay.preventDefault();
    var neyi = form.querySelector('#neyi').value.trim();
    var tahmin = form.querySelector('#tahmin').value.trim();
    var durakMetni = secim.options[secim.selectedIndex].textContent;

    var metin =
      'Artı Fizik sorusu\n' +
      'Harita ve durak: ' + durakMetni + '\n\n' +
      'Neyi anlamadım:\n' + neyi + '\n\n' +
      'Tahminim:\n' + (tahmin || '-');

    kopyala(metin).then(function () {
      goster('Soru kopyalandı. Aşağıdaki hesaplardan birini açıp mesaj olarak yapıştır.');
    }, function () {
      goster('Kopyalanamadı. Sorunu aşağıdaki hesaplardan birine doğrudan yazabilirsin.');
    });
  });

  function goster(yazi) {
    durum.textContent = yazi;
    durum.hidden = false;
  }

  // Önce tarayıcının pano arayüzü; yoksa ya da izin vermezse eski yöntem.
  function kopyala(metin) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(metin).catch(function () {
        return eskiYontem(metin);
      });
    }
    return eskiYontem(metin);
  }

  function eskiYontem(metin) {
    return new Promise(function (coz, reddet) {
      var alan = document.createElement('textarea');
      alan.value = metin;
      alan.setAttribute('readonly', '');
      alan.style.position = 'fixed';
      alan.style.top = '-1000px';
      document.body.appendChild(alan);
      alan.select();
      var tamam = false;
      try {
        tamam = document.execCommand('copy');
      } catch (hata) {
        tamam = false;
      }
      document.body.removeChild(alan);
      if (tamam) coz(); else reddet();
    });
  }
})();
