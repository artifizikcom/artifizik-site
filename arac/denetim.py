"""Yayın denetimi. Hata bulursa listeler ve 1 koduyla biter.

python3 arac/denetim.py           depodaki sayfalar (yayından önce)
python3 arac/denetim.py --canli   artifizik.com'daki sayfalar depodakiyle aynı mı (yayından sonra)
"""
import concurrent.futures, os, pathlib, re, shutil, subprocess, sys, tempfile, urllib.error, urllib.request
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

KOK = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://artifizik.com/"
UST = "ArtıFizikDefterlerYouTubeHakkımdaİletişim"   # üst başlıkta görünen yazı, boşluksuz
hatalar = []
hata = lambda yer, ne: hatalar.append(f"{yer}: {ne}")


class Sayfa(HTMLParser):
    def __init__(self, metin):
        super().__init__()
        self.baglar, self.kimlikler, self.meta = [], [], {}
        self.baslik = self.ust = ""
        self.canonical, self._yer = "", []
        self.feed(metin)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"): self.kimlikler.append(a["id"])
        if tag == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content") or ""
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a["href"]
        for k in ("href", "src"):
            if a.get(k): self.baglar.append(a[k])
        if tag == "meta" and a.get("http-equiv") == "refresh": self.baglar.append(a["content"].split("url=", 1)[1])
        if tag in ("title", "header"): self._yer.append(tag)

    def handle_endtag(self, tag):
        if self._yer and self._yer[-1] == tag: self._yer.pop()

    def handle_data(self, m):
        if self._yer == ["title"]: self.baslik += m
        elif "header" in self._yer: self.ust += m


def adres(yol):
    return SITE + re.sub(r"(^|/)index\.html$", r"\1", yol)


def site_haritasi():
    return re.findall(r"<loc>(.*?)</loc>", (KOK / "sitemap.xml").read_text())


def dosya(url):
    """Adresin depodaki dosyası; yoksa None."""
    yol = unquote(urlsplit(url).path).lstrip("/")
    p = KOK / yol
    if p.is_dir(): p = p / "index.html"
    return p if p.is_file() else None


def depo():
    sayfalar = {str(p.relative_to(KOK)): Sayfa(p.read_text())
                for p in sorted(KOK.rglob("*.html")) if ".git" not in p.parts and "arac" not in p.parts}
    harita, acik = site_haritasi(), []
    for yol, s in sayfalar.items():
        url = adres(yol)
        kapali = "noindex" in s.meta.get("robots", "")
        if not s.baslik.strip(): hata(yol, "başlık yok")
        for k, n in Counter(s.kimlikler).items():
            if n > 1: hata(yol, f"'{k}' kimliği {n} kez var")
        for b in s.baglar:
            tam = urljoin(url, b)
            if not tam.startswith(SITE): continue
            d = dosya(tam)
            if d is None: hata(yol, f"kırık bağlantı {b}"); continue
            parca, hedef = urlsplit(tam).fragment, sayfalar.get(str(d.relative_to(KOK)))
            # Eski harita sayfasının durakları betikle açılır, kimlik olarak bulunmaz.
            if parca and hedef and parca not in hedef.kimlikler and "/haritalar/" not in tam and not yol.startswith("haritalar/"):
                hata(yol, f"bağlantının gittiği yer yok {b}")
        if kapali:
            if url in harita: hata(yol, "aramaya kapalı ama site haritasında")
            continue
        acik.append(yol)
        if url not in harita: hata(yol, "aramaya açık ama site haritasında yok")
        if s.canonical != url: hata(yol, f"canonical adresi yanlış: {s.canonical or 'yok'}")
        if not s.meta.get("description"): hata(yol, "açıklama yok")
        if "".join(s.ust.split()) != UST:
            hata(yol, f"üst başlıkta beklenmeyen yazı: {s.ust.strip()[:60]}")
        if "Bu dersi hazırlıyorum" in (KOK / yol).read_text(): hata(yol, "hazırlanmakta olan ders aramaya açık")
    if "".join(sayfalar["404.html"].ust.split()) != UST:
        hata("404.html", "üst başlıkta beklenmeyen yazı")
    for ad, al in (("başlık", lambda s: s.baslik), ("açıklama", lambda s: s.meta.get("description"))):
        for m, n in Counter(al(sayfalar[y]) for y in acik).items():
            if n > 1: hata("aramaya açık sayfalar", f"aynı {ad} {n} sayfada: {m}")
    for u in harita:
        if dosya(u) is None: hata("sitemap.xml", f"olmayan sayfa {u}")

    # Üreteç yeniden çalışınca depodakiyle aynı sayfalar çıkmalı.
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        shutil.copytree(KOK, t / "s", ignore=shutil.ignore_patterns(".git", "__pycache__"))
        r = subprocess.run([sys.executable, str(KOK / "arac/site.py")], env={**os.environ, "ARTI_KOK": str(t / "s")}, capture_output=True, text=True)
        if r.returncode: hata("arac/site.py", (r.stderr or r.stdout).strip()[-300:])
        for p in (t / "s").rglob("*"):
            y = p.relative_to(t / "s")
            if p.is_file() and (not (KOK / y).exists() or p.read_bytes() != (KOK / y).read_bytes()):
                hata(str(y), "güncel değil; python3 arac/site.py çalıştır")
    return f"{len(sayfalar)} sayfa denetlendi, {len(acik)} tanesi aramaya açık"


def canli():
    yollar = [str(p.relative_to(KOK)) for p in KOK.rglob("*") if p.is_file() and p.suffix in (".html", ".css", ".js", ".pdf", ".xml", ".txt", ".woff2")
              and not {".git", "arac"} & set(p.parts)]

    def bak(yol):
        try:
            with urllib.request.urlopen(adres(yol), timeout=30) as y: govde = y.read()
        except urllib.error.HTTPError as h: return yol, f"yayında {h.code}"
        except OSError as h: return yol, f"ulaşılamadı ({h})"
        return yol, None if govde == (KOK / yol).read_bytes() else "yayındaki hâli depodakinden farklı (yeni yayınlandıysa birkaç dakika bekle)"

    with concurrent.futures.ThreadPoolExecutor(8) as h:
        for yol, sorun in h.map(bak, yollar):
            if sorun: hata(yol, sorun)
    try:
        urllib.request.urlopen(SITE + "olmayan-sayfa", timeout=30); hata("404", "olmayan sayfa 'bulunamadı' demiyor")
    except urllib.error.HTTPError as h:
        if h.code != 404: hata("404", f"beklenmeyen yanıt {h.code}")
    return f"{len(yollar)} dosya yayındaki siteyle karşılaştırıldı"


ozet = canli() if "--canli" in sys.argv else depo()
print("\n".join(f"HATA  {h}" for h in hatalar) + ("\n" if hatalar else "") + f"{ozet}; {len(hatalar)} hata.")
sys.exit(bool(hatalar))
