// Her sayfa türünün telefon ve bilgisayar görüntüsünü alır.  node arac/goruntu.js [klasör]
// Playwright ister (Claude Code'un bulut ortamında hazır gelir). Ayrıca yana taşan sayfaları ve betik hatalarını yazar.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const KOK = path.resolve(__dirname, '..'), CIKTI = process.argv[2] || '/tmp/goruntu';
const SAYFALAR = { ana: '/', sinif: '/10/', bos_sinif: '/11/', istasyon: '/10-1-3/', ders: '/10-1-3/3/', soru: '/10-1-3/3/soru/',
  sozel_ders: '/9-1-1/', hazirlanan: '/10-2-1/', hakkimda: '/hakkimda.html', iletisim: '/iletisim/', bulunamadi: '/404.html', eski_harita: '/haritalar/hareket-grafikleri.html' };
const TUR = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.pdf': 'application/pdf' };

const sunucu = http.createServer((istek, yanit) => {
  let p = path.join(KOK, decodeURIComponent(istek.url.split('?')[0]));
  if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  if (!fs.existsSync(p)) { yanit.writeHead(404); return yanit.end(); }
  yanit.writeHead(200, { 'content-type': TUR[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(yanit);
});

sunucu.listen(0, async () => {
  const taban = `http://localhost:${sunucu.address().port}`;
  fs.mkdirSync(CIKTI, { recursive: true });
  const tarayici = await chromium.launch();
  let sorun = 0;
  for (const [cihaz, width, height] of [['telefon', 390, 844], ['bilgisayar', 1280, 800]]) {
    const sayfa = await tarayici.newPage({ viewport: { width, height } });
    let yer = '';
    const yaz = (m) => { sorun++; console.log(`SORUN  ${cihaz} ${yer}: ${m}`); };
    sayfa.on('pageerror', (h) => yaz(h.message));
    sayfa.on('requestfailed', (i) => yaz(`yüklenmedi ${i.url()}`));
    sayfa.on('response', (y) => { if (y.status() >= 400) yaz(`${y.status()} ${y.url()}`); });
    sayfa.on('request', (i) => { if (!i.url().startsWith(taban) && !i.url().startsWith('data:')) yaz(`dışarıya istek ${i.url()}`); });
    for (const [ad, url] of Object.entries(SAYFALAR)) {
      yer = url;
      await sayfa.goto(taban + url, { waitUntil: 'networkidle' });
      const tasma = await sayfa.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      if (tasma > 0) yaz(`sayfa ${tasma} piksel yana taşıyor`);
      await sayfa.screenshot({ path: path.join(CIKTI, `${ad}-${cihaz}.png`) });
    }
    await sayfa.close();
  }
  await tarayici.close(); sunucu.close();
  console.log(`${Object.keys(SAYFALAR).length * 2} görüntü: ${CIKTI}; ${sorun} sorun.`);
  process.exit(sorun ? 1 : 0);
});
