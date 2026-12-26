"""Artı Fizik sitesini arac/veri.py'den üretir.

Çalıştırma (depo kökünde):  python3 arac/site.py
Yazdığı dosyalar: index.html, 9/ 10/ 11/ 12/ (sınıf defterleri), hakkimda.html, iletisim/, 404.html, her öğrenme çıktısı ve ders için
<kod>/index.html, <kod>/<n>/index.html ve .../soru/index.html (KISA-ADRESLER.md'deki adresler).
Ayrıca Google için sitemap.xml (yalnız aramaya açık sayfalar) ve robots.txt.
Yayından önce ve sonra:  python3 arac/denetim.py  (CLAUDE.md, "Değişiklikten sonra")
Dokunmadığı dosyalar: haritalar/, hg/ ve diğer her şey.
Sayfalar düz HTML'dir; sitenin çalışması için bu betiğe gerek yoktur.
"""
import datetime, html, json, pathlib, re, sys, zoneinfo
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from veri import ARAMA, UNITELER, YAYIN, RENK
from ornekler import ORNEKLER

import os
KOK = pathlib.Path(os.environ.get("ARTI_KOK") or pathlib.Path(__file__).resolve().parent.parent)
KOK_ARAC = pathlib.Path(__file__).resolve().parent
SURUM = "2026122602"          # css/defter.css, js/video.js ve js/defter.js değişince artır (önbellek)
TELIF = "artifizik.com · © 2026 Sercan Şahin — Artı Fizik · Tüm hakları saklıdır."
GIZLILIK = "Bu sitede çerez kullanmıyorum, senden hiçbir kişisel bilgi toplamıyorum."
LOGO = '<svg width="34" height="34" viewBox="0 0 38 38" fill="none" aria-hidden="true"><circle cx="19" cy="19" r="17" stroke="#1b2433" stroke-width="2.5"/><path d="M19 10.5v17M10.5 19h17" stroke="#d9651b" stroke-width="3.5" stroke-linecap="round"/></svg>'
e = lambda s: html.escape(str(s), quote=True)

# ---------- veri düzeni ----------
CIKTILAR = []   # her öğrenme çıktısı (istasyon)
DERSLER = []    # her ders, sınıf içindeki sırasıyla
for sinif, unite, liste in UNITELER:
    for kod, kisa, ifade, sozel, adlar in liste:
        c = dict(sinif=sinif, unite=unite, kod=kod, kisa=kisa, ifade=ifade, sozel=bool(sozel), renk=RENK[unite], dersler=[])
        for i, ad in enumerate(adlar, 1):
            adres = kod if len(adlar) == 1 else f"{kod}/{i}"
            y = YAYIN.get(adres, {})
            d = dict(cikti=c, no=i, ad=ad, adres=adres, video=y.get("video", ""), soru=y.get("soru", ""), notdos=y.get("not", ""), sorunot=y.get("soru_not", ""))
            d["acik"] = bool(d["video"] or d["notdos"])
            c["dersler"].append(d); DERSLER.append(d)
        CIKTILAR.append(c)
for c in CIKTILAR:
    for d in c["dersler"]:
        for dos in (d["notdos"], d["sorunot"]):
            if dos and not (KOK / "notlar" / dos).exists():
                sys.exit(f"Eksik dosya: notlar/{dos} ({d['adres']})")

kodnokta = lambda kod: "FİZ." + kod.replace("-", ".")
def unite_ciktilari(c): return [x for x in CIKTILAR if x["sinif"] == c["sinif"] and x["unite"] == c["unite"]]

# ---------- arama motorları ----------
SITE = "https://artifizik.com/"
# Search Console sahiplik kodu. Herkese açıktır; silinirse Google raporları kapanır.
GOOGLE_KODU = "iHwFOyYABbUjMS3g8rT27XVSpoSmICRwvbfS5YubzUE"
BUGUN = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Istanbul")).date().isoformat()
HARITA = KOK / "sitemap.xml"
ESKI_TARIH = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", HARITA.read_text())) if HARITA.exists() else {}
ARAMADA = {}    # aramaya açık sayfalar: adres -> son değişiklik günü (sitemap.xml)

def json_ld(veri):
    """Google'ın okuduğu, sayfada görünmeyen bilgi (yapılandırılmış veri)."""
    return '\n  <script type="application/ld+json">' + json.dumps(veri, ensure_ascii=False).replace("<", "\\u003c") + "</script>"

def yol_izi(*adimlar):
    """Sayfanın sitedeki yeri: (ad, adres) çiftleri. Google sonuçta bağlantı yerine bunu gösterebilir."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": ad, "item": SITE + adres} for i, (ad, adres) in enumerate((("Artı Fizik", ""),) + adimlar, 1)]}

def baslik_yaz(m):
    """Türkçe başlık yazımı: her sözcük büyük harfle başlar; ve, ile, mi gibi sözcükler küçük kalır."""
    buyut = lambda k: k if k in ("ve", "ile", "mi", "mı", "mu", "mü") else {"i": "İ", "ı": "I"}.get(k[:1], k[:1].upper()) + k[1:]
    return re.sub(r"[^\W\d_]+", lambda k: buyut(k[0]), m)

def konu_adi(d):
    """Google'da görünen ders başlığı: ARAMA'da varsa o, yoksa dersin adı."""
    return ARAMA.get(d["adres"]) or baslik_yaz(d["ad"])

# ---------- sayfa iskeleti ----------
def sayfa(yol, baslik, aciklama, govde, aktif="", betik=False, robots="", defter=False, iz=None):
    """robots boşsa sayfa aramaya açıktır ve site haritasına girer. iz: yapılandırılmış veri."""
    menu = [("/#raf", "Defterler", "raf"), ("https://www.youtube.com/@artifizikcom", "YouTube", ""), ("/hakkimda.html", "Hakkımda", "hakkimda"), ("/iletisim/", "İletişim", "iletisim")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k and k == aktif else ""}>{a}</a>' for h, a, k in menu)
    tam = baslik if baslik.startswith("Artı Fizik") else f"{baslik} | Artı Fizik"
    url = SITE + yol.replace("index.html", "")
    js = f'\n  <script src="/js/video.js?v={SURUM}" defer></script>' if betik else ""
    if defter: js += f'\n  <script src="/js/defter.js?v={SURUM}" defer></script>'
    rb = f'\n  <meta name="robots" content="{robots}">' if robots else f'\n  <link rel="canonical" href="{e(url)}">'
    if iz and not robots: rb += json_ld(iz)
    if yol == "index.html": rb += f'\n  <meta name="google-site-verification" content="{GOOGLE_KODU}">'
    s = f'''<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(tam)}</title>
  <meta name="description" content="{e(aciklama)}">{rb}
  <meta property="og:title" content="{e(tam)}">
  <meta property="og:description" content="{e(aciklama)}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="tr_TR">
  <meta property="og:url" content="{e(url)}">
  <!-- Bu sayfayı arac/site.py üretir; elle değiştirme, veriyi arac/veri.py'de düzenle. -->
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/css/defter.css?v={SURUM}">{js}
</head>
<body>
  <a class="atla" href="#icerik">İçeriğe geç</a>
  <header class="ust">
    <a class="marka" href="/">{LOGO}<span>Artı Fizik</span></a>
    <nav aria-label="Ana menü">{nav}</nav>
  </header>
  <main id="icerik">
{govde}
  </main>
  <footer>
    <p>{GIZLILIK}</p>
    <p>{TELIF}</p>
  </footer>
</body>
</html>
'''
    p = KOK / yol
    p.parent.mkdir(parents=True, exist_ok=True)
    if not robots:   # içerik değişmediyse eski tarih kalır; Google yanlış tarihli haritaya güvenmez
        oz = lambda m: re.sub(r"\?v=\d+", "", m)
        ayni = p.exists() and oz(p.read_text()) == oz(s)
        ARAMADA[url] = ESKI_TARIH.get(url, BUGUN) if ayni else BUGUN
    p.write_text(s)

# ---------- metro haritası ----------
def sar(metin, n=18):
    satir, sat = [], ""
    for k in metin.split():
        if sat and len(sat) + 1 + len(k) > n: satir.append(sat); sat = k
        else: sat = (sat + " " + k).strip()
    satir.append(sat); return satir

def harita(sinif):
    uniteler = [(u, [c for c in CIKTILAR if c["sinif"] == sinif and c["unite"] == u]) for s, u, _ in UNITELER if s == sinif]
    Y0, DY, W = 96, 172, 900
    H = Y0 + DY * (len(uniteler) - 1) + 96
    o = [f'<svg class="harita" viewBox="0 0 {W} {H}" role="group" aria-label="{sinif}. sınıf fizik haritası: her ünite bir hat, her öğrenme çıktısı bir istasyon">']
    for r, (u, cs) in enumerate(uniteler):
        y, renk = Y0 + r * DY, RENK[u]
        x0, x1 = 196, 868
        o.append(f'<g><line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{renk}" stroke-width="10" stroke-linecap="round"/>')
        sat = sar(u, 16)
        for j, t in enumerate(sat):
            o.append(f'<text class="hatadi" x="20" y="{y + 6 - 10 * (len(sat) - 1) + 20 * j}" fill="{renk}">{e(t)}</text>')
        n = len(cs); xa, xb = 250, 812
        for i, c in enumerate(cs):
            x = round(xa + i * (xb - xa) / (n - 1)) if n > 1 else (xa + xb) // 2
            k = len(c["dersler"])
            et = f'{kodnokta(c["kod"])} {c["kisa"]}' + (f', {k} ders' if k > 1 else "")
            o.append(f'<a href="/{c["kod"]}/" aria-label="{e(et)}">')
            if k == 1:
                o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#fffdf8" stroke="{renk}" stroke-width="3.5"/>')
            else:
                w = 24 + (k - 1) * 14
                o.append(f'<rect x="{x - w / 2}" y="{y - 12}" width="{w}" height="24" rx="12" fill="#fffdf8" stroke="{renk}" stroke-width="3.5"/>')
                for j in range(k):
                    o.append(f'<circle cx="{x - (k - 1) * 7 + j * 14}" cy="{y}" r="3" fill="{renk}"/>')
            ad = sar(c["kisa"], 20)
            if i % 2 == 0:   # altta
                o.append(f'<text class="kod" x="{x}" y="{y + 36}" text-anchor="middle">{kodnokta(c["kod"])}</text>')
                for j, t in enumerate(ad):
                    o.append(f'<text x="{x}" y="{y + 55 + 18 * j}" text-anchor="middle">{e(t)}</text>')
            else:            # üstte
                for j, t in enumerate(reversed(ad)):
                    o.append(f'<text x="{x}" y="{y - 24 - 18 * j}" text-anchor="middle">{e(t)}</text>')
                o.append(f'<text class="kod" x="{x}" y="{y - 24 - 18 * len(ad)}" text-anchor="middle">{kodnokta(c["kod"])}</text>')
            o.append('</a>')
        o.append('</g>')
    o.append('</svg>')
    return "\n".join(o)

def hat_seridi(c_bu):
    cs = unite_ciktilari(c_bu); n = len(cs); renk = c_bu["renk"]
    o = [f'<svg class="hat-seridi" viewBox="0 0 640 64" role="group" aria-label="{e(c_bu["unite"])} hattı">',
         f'<line x1="16" y1="22" x2="624" y2="22" stroke="{renk}" stroke-width="8" stroke-linecap="round"/>']
    for i, c in enumerate(cs):
        x = round(40 + i * 560 / (n - 1)) if n > 1 else 320
        bu = c is c_bu
        o.append(f'<a href="/{c["kod"]}/" aria-label="{e(kodnokta(c["kod"]) + " " + c["kisa"])}"{" aria-current=\"location\"" if bu else ""}>')
        o.append(f'<circle cx="{x}" cy="22" r="{11 if bu else 8}" fill="{"#b04a0c" if bu else "#fffdf8"}" stroke="{"#b04a0c" if bu else renk}" stroke-width="3"/>')
        o.append(f'<text x="{x}" y="54" text-anchor="middle"{" class=\"bu\"" if bu else ""}>{c["kod"].replace("-", ".")}</text></a>')
    o.append('</svg>')
    return "\n".join(o)

def ust_kisim(c):
    return (f'<p class="ust-bilgi"><a href="/{c["sinif"]}/">{c["sinif"]}. sınıf</a>, {e(c["unite"])} hattı</p>\n'
            + hat_seridi(c) + "\n"
            + f'<span class="hat-rozeti" style="background:{c["renk"]}">{kodnokta(c["kod"])}</span>')

def halkalar(d_bu):
    c = d_bu["cikti"]
    if len(c["dersler"]) == 1: return ""
    o = [f'<p class="kucuk">Bu istasyonda {len(c["dersler"])} ders var. Bu, {d_bu["no"]}. ders.</p><ol class="sayfalar" style="--hat:{c["renk"]}">']
    for d in c["dersler"]:
        if d is d_bu:
            o.append(f'<li><span class="halka halka--secili" aria-hidden="true">{d["no"]}</span><span aria-current="page">{e(d["ad"])}</span></li>')
        else:
            o.append(f'<li><span class="halka" aria-hidden="true">{d["no"]}</span><a href="/{d["adres"]}/">{e(d["ad"])}</a></li>')
    o.append('</ol>')
    return "\n".join(o)

def video(kimlik, baslik):
    return (f'<div class="video"><a class="oynat" href="https://www.youtube.com/watch?v={e(kimlik)}" data-id="{e(kimlik)}" data-baslik="{e(baslik)}">'
            '<svg width="72" height="72" viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="34" fill="#d9651b"/><path d="M29 22v28l22-14z" fill="#fffdf8"/></svg>'
            f'<span>Videoyu oynat</span><span class="kucuk" style="color:#e9e2d2">Oynat\'a basınca video YouTube\'dan yüklenir.</span></a></div>')

def gezinti(onceki, sonraki):
    o = ['<nav class="sayfa-gezinti" aria-label="Dersler arasında">']
    o.append(f'<a href="/{onceki["adres"]}/"><span class="yon">← Önceki ders</span>{e(onceki["ad"])}</a>' if onceki else '<span></span>')
    o.append(f'<a href="/{sonraki["adres"]}/" style="text-align:right"><span class="yon">Sonraki ders →</span>{e(sonraki["ad"])}</a>' if sonraki else '<span></span>')
    o.append('</nav>')
    return "\n".join(o)

# ---------- video kısa adresleri (ders notlarındaki QR'lar) ----------
def video_adresi(yol, kimlik, baslik, bekleme):
    """Video herkese açıksa YouTube'a, değilse dersin "hazırlıyorum" sayfasına yönlendirir."""
    hedef = f"https://www.youtube.com/watch?v={kimlik}" if kimlik else bekleme
    p = KOK / yol / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'''<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(baslik)} | Artı Fizik</title>
  <meta name="robots" content="noindex">
  <!-- Kısa adres: artifizik.com/{yol} (ders notundaki QR). Adres asla değişmez; hedefi arac/site.py yazar. KISA-ADRESLER.md -->
  <meta http-equiv="refresh" content="0; url={e(hedef)}">
  <script>location.replace('{hedef}');</script>
</head>
<body>
  <p><a href="{e(hedef)}">{e(baslik)}</a></p>
</body>
</html>
''')

# ---------- ders ve soru sayfaları ----------
def soru_indir(d):
    """Soru çözümü PDF'inin düğmesi; dosya yoksa hiçbir şey görünmez."""
    return f'<p><a class="dugme dolu" href="/notlar/{e(d["sorunot"])}" download>Soru çözümünü indir (PDF)</a></p>' if d["sorunot"] else ""


for idx, d in enumerate(DERSLER):
    c = d["cikti"]
    ayni = [x for x in DERSLER if x["cikti"]["sinif"] == c["sinif"]]
    j = ayni.index(d)
    onceki = ayni[j - 1] if j > 0 else None
    sonraki = ayni[j + 1] if j + 1 < len(ayni) else None
    g = [f'<article class="defter">', ust_kisim(c), f'<h1>{e(d["ad"])}</h1>',
         f'<p class="cikti"><b>Öğrenme çıktısı:</b> {e(c["ifade"])}</p>', halkalar(d)]
    if not d["acik"]:
        g.append('<p class="hazirlik">Bu dersi hazırlıyorum.</p>')
    else:
        g.append('<section class="bolum"><h2>Ders videosu</h2>' + (video(d["video"], d["ad"]) if d["video"] else '<a class="dugme dugme--yakinda">Ders videosu yakında</a>') + '</section>')
        g.append('<section class="bolum"><h2>Ders notu</h2>' + (f'<p><a class="dugme dolu" href="/notlar/{e(d["notdos"])}" download>Ders notunu indir (PDF)</a></p>' if d["notdos"] else '<a class="dugme dugme--yakinda">Ders notu yakında</a>') + '</section>')
        if not c["sozel"]:
            g.append('<section class="bolum"><h2>Soru çözümü</h2>' + (f'<p><a class="dugme" href="/{d["adres"]}/soru/">Soru çözümü videosu</a></p>' if d["soru"] else '<a class="dugme dugme--yakinda">Soru çözümü videosu yakında</a>') + soru_indir(d) + '</section>')
    g.append(gezinti(onceki, sonraki)); g.append('</article>')
    acik = f'{c["sinif"]}. sınıf fizik, {c["unite"]} ünitesi, {kodnokta(c["kod"])}: {d["ad"]}{"" if d["ad"].endswith("?") else "."}'
    parca = [a for a, var in (("ders videosu", d["video"]), ("ders notu (PDF)", d["notdos"]), ("soru çözümü", d["soru"])) if var]
    icinde = " " + (", ".join(parca[:-1]) + " ve " + parca[-1] if len(parca) > 1 else "".join(parca)).capitalize().replace("(pdf)", "(PDF)") + "."
    sinif_iz = (f'{c["sinif"]}. sınıf fizik', f'{c["sinif"]}/')
    iz = [sinif_iz] + ([(c["kisa"], f'{c["kod"]}/')] if len(c["dersler"]) > 1 else []) + [(d["ad"], f'{d["adres"]}/')]
    # Yayınlanmamış ders aramaya kapalıdır; YAYIN'a yazılınca kendiliğinden açılır.
    sayfa(f'{d["adres"]}/index.html', f'{konu_adi(d)} | {c["sinif"]}. Sınıf Fizik', acik + (icinde if d["acik"] else " Bu dersi hazırlıyorum."), "\n".join(g),
          betik=bool(d["video"]), robots="" if d["acik"] else "noindex", iz=yol_izi(*iz))
    video_adresi(f'{d["adres"]}/video', d["video"], d["ad"] + ": ders videosu", f'/{d["adres"]}/')
    if not c["sozel"]:
        s = [f'<article class="defter">', ust_kisim(c), f'<h1>{e(d["ad"])}: soru çözümü</h1>']
        if d["soru"]:
            s.append('<section class="bolum">' + video(d["soru"], d["ad"] + ": soru çözümü") + '</section>')
            if d["sorunot"]: s.append('<section class="bolum">' + soru_indir(d) + '</section>')
        else:
            s.append('<p class="hazirlik">Bu dersin soru çözümü videosunu hazırlıyorum.</p>')
        s.append(f'<p><a href="/{d["adres"]}/">Dersin sayfasına dön</a></p></article>')
        sayfa(f'{d["adres"]}/soru/index.html', f'{konu_adi(d)}{"" if konu_adi(d).endswith("?") else ":"} Soru Çözümü | {c["sinif"]}. Sınıf Fizik', acik + (" Soru çözümü videosu" + (" ve PDF'i." if d["sorunot"] else ".") if d["soru"] else " Soru çözümünü hazırlıyorum."), "\n".join(s),
              betik=bool(d["soru"]), robots="" if d["soru"] else "noindex", iz=yol_izi(*iz, ("Soru çözümü", f'{d["adres"]}/soru/')))
        video_adresi(f'{d["adres"]}/soru/video', d["soru"], d["ad"] + ": soru çözümü videosu", f'/{d["adres"]}/soru/')

# ---------- istasyon sayfaları (birden çok dersli öğrenme çıktıları) ----------
for c in CIKTILAR:
    if len(c["dersler"]) == 1: continue
    cs = [x for x in CIKTILAR if x["sinif"] == c["sinif"]]
    j = cs.index(c)
    g = [f'<article class="defter">', ust_kisim(c), f'<h1>{e(c["kisa"])}</h1>',
         f'<p class="cikti"><b>Öğrenme çıktısı:</b> {e(c["ifade"])}</p>',
         f'<p>Bu istasyonda {len(c["dersler"])} ders var.</p>',
         f'<ol class="sayfalar" style="--hat:{c["renk"]}">']
    for d in c["dersler"]:
        g.append(f'<li><span class="halka" aria-hidden="true">{d["no"]}</span><a href="/{d["adres"]}/">{e(d["ad"])}</a>' + ('' if d["acik"] else ' <span class="durum">hazırlıyorum</span>') + '</li>')
    g.append('</ol>')
    o = cs[j - 1] if j > 0 else None; s = cs[j + 1] if j + 1 < len(cs) else None
    g.append('<nav class="sayfa-gezinti" aria-label="İstasyonlar arasında">'
             + (f'<a href="/{o["kod"]}/"><span class="yon">← Önceki istasyon</span>{e(o["kisa"])}</a>' if o else '<span></span>')
             + (f'<a href="/{s["kod"]}/" style="text-align:right"><span class="yon">Sonraki istasyon →</span>{e(s["kisa"])}</a>' if s else '<span></span>')
             + '</nav></article>')
    sayfa(f'{c["kod"]}/index.html', f'{baslik_yaz(c["kisa"])} Dersleri | {c["sinif"]}. Sınıf Fizik',
          f'{c["sinif"]}. sınıf fizik, {c["unite"]} ünitesi, {kodnokta(c["kod"])}. Dersler: {"; ".join(d["ad"] for d in c["dersler"])}.', "\n".join(g),
          robots="" if any(d["acik"] for d in c["dersler"]) else "noindex",
          iz=yol_izi((f'{c["sinif"]}. sınıf fizik', f'{c["sinif"]}/'), (c["kisa"], f'{c["kod"]}/')))

# ---------- ana sayfa ----------
ESKIZ = '''<svg class="eskiz" viewBox="0 0 520 150" role="img" aria-label="Bir grafik çizgisinin üç duraklı bir metro hattına dönüştüğü eskiz">
        <line x1="20" y1="130" x2="500" y2="130" stroke="#1b2433" stroke-width="1.5"/>
        <line x1="20" y1="10" x2="20" y2="130" stroke="#1b2433" stroke-width="1.5"/>
        <polyline points="20,120 140,60 260,60 340,90" fill="none" stroke="#d9651b" stroke-width="3" stroke-linejoin="round" stroke-dasharray="6 6"/>
        <polyline points="340,90 420,45 500,45" fill="none" stroke="#d9651b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="380" cy="67" r="9" fill="#fffdf8" stroke="#1b2433" stroke-width="3"/>
        <circle cx="440" cy="45" r="9" fill="#fffdf8" stroke="#1b2433" stroke-width="3"/>
        <circle cx="496" cy="45" r="9" fill="#fffdf8" stroke="#1b2433" stroke-width="3"/>
      </svg>'''
DEFTER = {9: "#1f5fa8", 10: "#b04a0c", 11: "#2f7d5b", 12: "#7a4f8f"}   # defterlerin kapak ve sırt renkleri
DOLU = {c["sinif"] for c in CIKTILAR}                                      # içinde ders olan defterler

def birim(m):
    """Sayı ile birimi aynı satırda tutar."""
    return re.sub(r"(\d) (?=(?:m|s)\b)", "\\1\u00a0", m)

def ornek_sayfa(o, yer):
    _, adres, baslik, cizimler, metin, dipnot = o
    d = next(x for x in DERSLER if x["adres"] == adres)
    cz = "".join((KOK_ARAC / "ornek" / f"{a}.svg").read_text().strip().replace("<svg ", '<svg aria-hidden="true" ', 1) for a in cizimler)
    return (f'<article class="yuz {yer}"><h3>{e(baslik)}</h3><div class="cizim{" cizim--iki" if len(cizimler) > 1 else ""}">{cz}</div>'
            + (f'<p class="dip">{e(dipnot)}</p>' if dipnot else "") + f'<p>{birim(e(metin))}</p>'
            f'<a class="derse" href="/{adres}/"><span class="hat-rozeti" style="background:{d["cikti"]["renk"]}">{kodnokta(d["cikti"]["kod"])}</span>{e(d["ad"])}{"" if d["acik"] else ' <span class="durum">hazırlıyorum</span>'}</a></article>')

def acilan_defter(sinif):
    """Kaydırdıkça sayfaları dönen defter. Betik çalışmazsa sayfalar yan yana, düz durur."""
    P = [o for o in ORNEKLER if o[0] == sinif]
    if len(P) < 2: return ""
    if len(P) % 2: P = P[:-1]
    n = len(P) // 2
    o = [f'<section class="cevir" style="--defter:{DEFTER[sinif]};--n:{n}" aria-label="{sinif}. sınıf defterinden örnek sayfalar"><div class="yol"><div class="sahne"><div class="kitap">']
    for i in range(n):
        on = f'<div class="yuz on on-kapak"><div class="etiket"><b>{sinif}. Sınıf</b><span>Fizik</span></div></div>' if i == 0 else ornek_sayfa(P[2 * i - 1], "on")
        o.append(f'<div class="yaprak{" yaprak--kapak" if i == 0 else ""}">{on}{ornek_sayfa(P[2 * i], "arka")}</div>')
    o.append(f'<div class="yaprak yaprak--son">{ornek_sayfa(P[-1], "on")}</div></div></div></div>')
    o.append(f'<p class="defteri-ac"><a class="dugme dolu" href="/{sinif}/">{sinif}. sınıf defterini aç</a></p></section>')
    return "\n".join(o)

g = [f'''<div class="kapak" id="harita">
  <div class="kapak-ic">
    <div>
      <div class="etiket">
        <h1>Fizik defterim</h1>
        <p class="el">Merak ettiklerim, öğrendiklerim ve keşfettiklerim.</p>
        <div class="cizgi"></div>
      </div>
      <p class="giris">Konuları kendi çalışma hızında, durak durak ilerleyerek öğrenebilirsin.</p>
    </div>
    {ESKIZ}
  </div>
</div>
<nav class="raf" id="raf" aria-label="Sınıf defterleri"><ul>''']
for sinif in (9, 10, 11, 12):
    g.append(f'<li><a class="sirt{"" if sinif in DOLU else " sirt--bos"}" id="s{sinif}" href="/{sinif}/" style="--defter:{DEFTER[sinif]}"><span>{sinif}. Sınıf Fizik</span></a></li>')
g.append('</ul></nav>')
g += [acilan_defter(s) for s in (9, 10)]
sayfa("index.html", "Artı Fizik: 9. ve 10. Sınıf Fizik Dersleri", "Lise fiziği için reklamsız ve ücretsiz bir fizik defteri: 9. ve 10. sınıf konuları, ders videoları ve ders notları.", "\n".join(g), aktif="raf", defter=True,
      iz={"@context": "https://schema.org", "@type": "WebSite", "name": "Artı Fizik", "alternateName": "artifizik.com", "url": SITE})

# ---------- sınıf defterleri ----------
for sinif in (9, 10, 11, 12):
    g = [f'<section class="defter" style="--defter:{DEFTER[sinif]}">']
    if sinif not in DOLU:
        g.append(f'<h1>{sinif}. sınıf fizik</h1><p class="hazirlik">Bu defterin sayfaları henüz boş. Hazırladıkça dolduracağım.</p><p><a class="dugme" href="/#raf">Defterlere dön</a></p></section>')
        sayfa(f"{sinif}/index.html", f"{sinif}. sınıf fizik", f"{sinif}. sınıf fizik defterinin sayfaları henüz boş.", "\n".join(g), robots="noindex")
        continue
    g.append('<p class="ust-bilgi">Defterin içindeki katlanmış harita</p>')
    g.append(f'<h1>{sinif}. sınıf fizik haritası</h1>')
    g.append('<p>Her ünite bir hat, her öğrenme çıktısı bir istasyon. Bir istasyona dokunursan o konunun derslerine geçersin. Uzun istasyonlarda birden çok ders var.</p>')
    g.append(f'<div class="katli"><div class="harita-kaydir">{harita(sinif)}</div></div><p class="kucuk kaydir-not">Haritayı parmağınla yana kaydırabilirsin. Bütün istasyonlar aşağıdaki içindekiler listesinde de var.</p>')
    g.append('<h2 style="font-size:24px;margin:0 0 16px">İçindekiler</h2>')
    for s, u, _ in UNITELER:
        if s != sinif: continue
        g.append(f'<div class="unite" style="--hat:{RENK[u]}"><h3>{e(u)}</h3><ol class="icindekiler">')
        for c in CIKTILAR:
            if c["sinif"] != sinif or c["unite"] != u: continue
            hic = not any(d["acik"] for d in c["dersler"])
            dur = ' <span class="durum">hazırlıyorum</span>'
            if len(c["dersler"]) == 1:
                d = c["dersler"][0]
                g.append(f'<li><a class="istasyon" href="/{d["adres"]}/"><span class="kod">{kodnokta(c["kod"])}</span>{e(d["ad"])}</a>{dur if hic else ""}</li>')
                continue
            g.append(f'<li><a class="istasyon" href="/{c["kod"]}/"><span class="kod">{kodnokta(c["kod"])}</span>{e(c["kisa"])}</a>{dur if hic else ""}<ol>')
            for d in c["dersler"]:
                g.append(f'<li><span class="halka" aria-hidden="true">{d["no"]}</span><a href="/{d["adres"]}/">{e(d["ad"])}</a>' + ('' if d["acik"] or hic else dur) + '</li>')
            g.append('</ol></li>')
        g.append('</ol></div>')
    g.append('</section>')
    unite_adlari = [u for s, u, _ in UNITELER if s == sinif]
    sayfa(f"{sinif}/index.html", f"{sinif}. Sınıf Fizik Dersleri", f"{sinif}. sınıf fizik haritası ve içindekiler: {', '.join(unite_adlari[:-1])} ve {unite_adlari[-1]} üniteleri. Ders videoları, ders notları ve soru çözümleri.", "\n".join(g),
          iz=yol_izi((f"{sinif}. sınıf fizik", f"{sinif}/")))

# ---------- hakkımda ----------
# Eskiden hakkimda.html iletişim sayfasıydı. Eski hakkimda.html#iletisim bağlantıları /iletisim/ sayfasına gider;
# betik çalışmazsa sayfanın sonundaki "bana yazabilirsin" satırında durur. Bu kimliği ve yönlendirmeyi silme.
sayfa("hakkimda.html", "Hakkımda", "Artı Fizik'i kim, neden ve nasıl hazırlıyor? Fizik öğretmeni Sercan Şahin anlatıyor.", """<script>if (location.hash === "#iletisim") location.replace("/iletisim/");</script>
<article class="defter hakkimda">
<h1>Merhaba, ben Sercan Şahin.</h1>
<p class="giris">Fizik öğretmeniyim. Artı Fizik'i ben hazırlıyorum. Buradaki her şey ücretsiz ve reklamsız.</p>

<section>
<h2 class="soz">“Ben fizik yapamıyorum.”</h2>
<p>Bu cümlenin arkasında çoğu zaman aynı şeyi gördüm. Öğrencilerim bir formülü nasıl kullanacaklarını öğreniyor ama o formülün doğayı nasıl açıkladığını kavramakta zorlanıyor. Derste birlikte çözdüğümüz sorunun benzerini çözüyor, bağlam değişince aynı fiziksel ilkeyi fark edemiyor. Bu da zamanla fiziğe karşı bir ön yargı oluşturuyor, öğrenebileceklerine dair inançlarını zayıflatıyor.</p>
</section>

<section>
<h2>Artı Fizik'i neden hazırlıyorum?</h2>
<p>Formül ezberlemekten uzaklaşıp gözlem yapabilmeni, sorgulayabilmeni, model oluşturabilmeni ve çevrendeki fiziksel olayları açıklayabilmeni istiyorum. Artı Fizik'i, merakını koruyabileceğin ve kendi hızında öğrenebileceğin ücretsiz bir ortam olsun diye hazırlıyorum. Sitenin bir öğrencinin fizik defteri gibi görünmesi ve metro haritaları da bu yüzden.</p>
</section>

<section>
<h2>Nereye varmak istiyorum?</h2>
<p>Her lise öğrencisi nitelikli fizik eğitimine ücretsiz ulaşabilsin istiyorum. Bunun için 9'dan 12'ye bütün konuları tek bir fizik defterinde toplamayı hedefliyorum.</p>
</section>

<section>
<h2>Dersleri nasıl hazırlıyorum?</h2>
<ul>
<li>Her ders, Türkiye Yüzyılı Maarif Modeli fizik programındaki bir öğrenme çıktısına dayanıyor.</li>
<li>Konulara elimden geldiğince gerçek hayattan bir örnekle başlıyorum.</li>
<li>Önce anlamı, sonra formülü anlatıyorum.</li>
<li>Sık karıştırılan noktaları açıkça ele alıyorum.</li>
<li>Soruyu önce tek başına gösteriyorum, çözüm arkasından geliyor.</li>
</ul>
<p>Dersleri yapay zekâ desteğiyle hazırlıyorum. Videolardaki ses, kendi sesimin dijital kopyası. İnceleyip onaylamadığım hiçbir dersi yayınlamıyorum.</p>
</section>

<section>
<h2 class="soz">“Şimdi anladım!”</h2>
<p>Evrenin nasıl çalıştığını öğrenmekle yetinmiyor, neden öyle çalıştığını da sorguluyorum. Bir öğrencinin zihninde gerçekleşen o “Şimdi anladım!” anından da büyük mutluluk duyuyorum. Fizik öğretmenliğini bu yüzden seçtim.</p>
<p>Ondokuz Mayıs Üniversitesi Fizik Öğretmenliği mezunuyum ve yaklaşık 13 yıldır öğretmenim. Özel Anadolu ve fen liselerinde çalıştım, üniversiteye hazırlanan öğrencilere yıllarca rehberlik ettim. STEM, Erasmus ve TÜBİTAK projeleri yürüttüm ya da bu projelerde görev aldım. Şimdi bir devlet okulunda çalışıyorum.</p>
<p>Hâlâ eğitimlere katılıyor, yeni teknolojiler öğreniyor ve kendi öğretim yöntemlerimi sorguluyorum.</p>
</section>

<p class="son" id="iletisim">Bir hata görürsen ya da sormak istediğin bir şey olursa <a href="/iletisim/">bana yazabilirsin</a>.</p>
</article>""", aktif="hakkimda")

# ---------- iletişim ----------
from logolar import PLATFORM_LOGO
HESAP = [("https://www.youtube.com/@artifizikcom", "YouTube"), ("https://wa.me/artifizikcom", "WhatsApp"), ("https://t.me/artifizikcom", "Telegram"),
         ("https://www.instagram.com/artifizikcom/", "Instagram"), ("https://www.threads.com/@artifizikcom", "Threads"), ("https://www.tiktok.com/@artifizikcom", "TikTok"),
         ("https://open.spotify.com/user/314wyvruc2jzyvw5l7new32wxpb4", "Spotify"), ("https://x.com/artifizikcom", "X (Twitter)"),
         ("https://www.snapchat.com/add/artifizikcom", "Snapchat"), ("https://www.facebook.com/artifizikcom", "Facebook")]
sayfa("iletisim/index.html", "İletişim", "Artı Fizik'e artifizikcom kullanıcı adıyla ulaşabilirsin.",
      '<div class="defter iletisim" id="iletisim">\n<h1 class="ad" lang="en">artifizikcom</h1>\n<p class="not">Bana bu adla buralardan ulaşabilirsin:</p>\n<ul class="hesaplar" lang="en">'
      + "".join(f'<li><a href="{h}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{PLATFORM_LOGO[a]}"/></svg>{a}</a></li>' for h, a in HESAP) + '</ul>\n</div>', aktif="iletisim")

# ---------- 404 ----------
sayfa("404.html", "Sayfa bulunamadı", "Bu sayfa defterde yok.",
      '<article class="defter"><h1>Bu sayfa defterde yok.</h1><p>Adres yanlış yazılmış olabilir ya da bu sayfayı kaldırmış olabilirim.</p><p><a class="dugme dolu" href="/#raf">Defterlere dön</a></p></article>', robots="noindex")

# ---------- site haritası ----------
HARITA.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                  + "".join(f"  <url><loc>{u}</loc><lastmod>{t}</lastmod></url>\n" for u, t in ARAMADA.items()) + "</urlset>\n")
(KOK / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")

print(f"{len(DERSLER)} ders, {sum(1 for d in DERSLER if d['acik'])} açık; {len(ARAMADA)} sayfa aramaya açık; sayfalar yazıldı.")
