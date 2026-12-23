/* Tıkla-yükle video: Oynat'a basılmadan YouTube'a hiçbir istek gitmez.
   JavaScript kapalıysa bağlantı videoyu YouTube'da açar. */
document.querySelectorAll('.oynat[data-id]').forEach(function (a) {
  a.addEventListener('click', function (ev) {
    ev.preventDefault();
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(a.dataset.id) + '?autoplay=1&rel=0';
    f.title = a.dataset.baslik || 'Video';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    a.replaceWith(f);
  });
});
