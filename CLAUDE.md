# Artı Fizik web sitesi: Claude Code talimatları

## Proje
- artifizik.com'un kaynak dosyaları; artifizik.com.tr bu adrese yönlendirilir. GitHub Pages, `main` dalının kök klasöründen yayınlar. Derleme adımı yok: düz HTML, CSS ve JavaScript.
- Site sahibi fizik öğretmeni, programcı değil. Açıklamaları sade Türkçeyle yap; teknik bir terim gerekiyorsa bir cümleyle açıkla. Commit mesajları kısa ve Türkçe olsun.
- Hedef kitle lise öğrencileri. Pilot harita (Hareket grafikleri) 10. sınıf Kuvvet ve Hareket ünitesine aittir (FİZ.10.1.1). Diğer kapsam ve sınıf düzeyi kararları henüz kesin değil; bunları varsayma.

## Tasarım (değiştirme)
- Tasarım kaynağı: "Artı Fizik — Web Sitesi Önizleme" tasarımı (27.09.2026; 10. sınıf etiketi ve telif ibaresi sonradan işlendi). Ana sayfa, harita sayfası ve telefonda açılan durak sayfası bu tasarımın birebir karşılığıdır. 12.12.2026'da site sahibinin seçimiyle yazı tipleri ve etiket dili değişti ("B · Defter" seçeneği); renkler, sayfa düzeni ve metro haritası aynı kaldı.
- Kendi başına yeni bir görsel dil, renk, yazı tipi ya da sayfa düzeni önerme veya uygulama. Yeni sayfalar mevcut bileşenlerle ve `css/site.css` içindeki değişkenlerle yapılır. Tasarımda değişiklik yalnızca kullanıcı açıkça isterse yapılır.
- Renkler: kâğıt `#f5f1e8`, kart `#fffdf8`, mürekkep `#1b2433`, turuncu vurgu `#d9651b` (ana hat), koyu turuncu `#b04a0c` (seçili durak), mavi `#1f5fa8` (ileri hat), yeşil `#2f7d5b`. Kareli kâğıt dokusu `.kareli` ve `.kareli-acik` sınıflarında.
- Yazı tipleri (12.12.2026): Zilla Slab (başlıklar; yalnız 700) ve Fira Sans (metin ve etiketler; 400, 400 italik, 500, 600, 700). `fonts/` klasöründen yüklenir; dosyalar Türkçe harfleri, Yunan harflerini ve fizik işaretlerini (−, ×, ², ₀, →) kapsayacak biçimde kırpılmıştır. Yeni bir karakter gerekirse kırpılmış dosyada olup olmadığını kontrol et. Zilla Slab'da küçük Yunan harfleri (θ, λ, α) yok; başlıkta gerekirse Fira Sans'tan gelir. Eş aralıklı (monospace) yazı tipi kullanılmaz.
- Etiket dili (12.12.2026): etiketler normal yazımla yazılır; büyük harfli, harf aralığı açılmış ya da araya nokta (·) konmuş etiket dizisi kullanılmaz. Durak numarası haritadaki durak halkasıyla gösterilir (`.durak-no`, seçili durak `.durak-no--secili`). Öğretim programı kodu hat rozetinde durur (`.hat-rozeti`, ör. FİZ.10.1.1). Düğmelere süs oku eklenmez; ok yalnızca yön bildirdiğinde (önceki/sonraki durak) kullanılır. Eksen adlarında nicelik simgesi eğik, birim dik yazılır: *x* (m) (`.svg-nicelik`). Platform adları kendi yazımlarıyla yazılır (YouTube, WhatsApp, TikTok).
- SVG çizimlerindeki renkler doğrudan yazılıdır. Vurgu rengi değişirse SVG'lerdeki `#d9651b` değerlerini de güncelle.
- Henüz yayında olmayan bir dosyanın düğmesi (ör. ders notları) `href`'siz `<a>` ve `.dugme--yakinda` sınıfıyla, "yakında" ekiyle gösterilir (ör. "Ders notları yakında"). Dosya eklenince `href` verilir ve sınıf kaldırılır.
- Yenileme (20.12.2026, site sahibinin kararı): site "defter" kimliğiyle yeniden hazırlanıyor. Ana sayfa (`index.html`) şimdilik geçici bir "yakında" sayfası; eski ana sayfa `onceki-site` dalında duruyor. Yeni kimlik: çizgisiz defter kâğıdı (kare/milimetrik zemin yalnız grafik ve çizim alanlarında), yazı tipleri Literata 700 (başlık), Source Sans 3 400/600 (anlatım ve sayılar), Kalam 400 (kenar notları; Yunan harfleri Kalam'da yok, Source Sans 3'ten gelir). Dosyalar `fonts/` içinde kırpılmış woff2 olarak. Diğer sayfalar yeni tasarım yayına girene kadar Zilla Slab + Fira Sans ile kalıyor. İletişim (20.12.2026, site sahibinin isteği): `hakkimda.html` artık yalnızca iletişim sayfası (büyük "artifizikcom", "Bana bu adla buralardan ulaşabilirsin:" ve hesap hapları; yeni yazı tipleriyle). Hakkımda metni, e-posta adresi ve Gizlilik bölümü kaldırıldı; gizlilik cümlesi ("Bu sitede çerez kullanmıyorum, senden hiçbir kişisel bilgi toplamıyorum.") bu iki sayfanın alt bilgisinde duruyor; eski hâli `onceki-site` dalında. Aşağıdaki e-posta ve Gizlilik bölümüyle ilgili kurallar yeni site hazırlanırken yeniden ele alınacak.
- Yeni site (23.12.2026): `index.html` (kapak + 9. ve 10. sınıf metro haritaları + içindekiler), `hakkimda.html` (iletişim), `404.html`, her ders sayfası (kısa adresin kendisi: `9-1-1/`, `10-1-3/2/`, `.../soru/`) ve birden çok dersli öğrenme çıktılarının istasyon sayfaları (`10-1-3/`) `arac/site.py` ile `arac/veri.py`'den üretilir; elle düzenleme, veriyi değiştirip `python3 arac/site.py` çalıştır. Stiller `css/defter.css`, tıkla-yükle video `js/video.js` (ikisi değişince `site.py`'deki SURUM'u artır). Bir ders Sercan onaylayınca `veri.py`'deki YAYIN'a YouTube kimliği ve `notlar/` içindeki PDF adı yazılır; boş parça "yakında" görünür, hiçbir parçası yoksa "Bu dersi hazırlıyorum.". Hat renkleri `veri.py`'de (hardal ve petrol mavisi bu sitede eklendi). `haritalar/` ve `hg/` eski düzen, dokunulmadı.
- Alt bilgideki telif satırı bütün sayfalarda aynıdır: "artifizik.com · © 2026 Sercan Şahin — Artı Fizik · Tüm hakları saklıdır."

## Git düzeni
- Düzenlemeler yalnızca bu klasörde, Claude Code ile yapılır. GitHub web arayüzünden dosya düzenlenmez.
- Oturum başında `git pull` çalıştır. GitHub ayarlarından yapılan bazı işlemler (ör. özel alan adını kaydetmek) depoya kendiliğinden commit ekler.
- `git push` öncesinde değişikliklerin kısa özetini göster ve onay al.
- Depo herkese açık. Taslak, kaynak dosya (.pptx, .key vb.), kişisel veri ya da öğrenci bilgisi ekleme.

## İçerik ilkeleri
- Sitenin sesi (07.12.2026, site sahibinin kararı): metinler site sahibinin ağzından yazılır ("hazırlıyorum", "okuyacağım"), öğrenciye "sen" diye seslenir; cümleler etken, kısa ve günlük dilde olur. "Okunmaz", "yürünür", "açılır", "yapılmaz" gibi edilgen, broşür dilinde cümle kurma. Durak verilerindeki görev, soru ve cevap metinleri bu kuralın dışında değil ama içerik olarak ayrıca gözden geçirilmeden değiştirilmez.
- Gizlilik bölümünün ilk paragrafı kısa tutulur: "Bu sitede çerez kullanmıyorum, senden hiçbir kişisel bilgi toplamıyorum." (site sahibinin kararı).
- Ticari yönlendirme yok: reklam, sponsor, ücretli ürün, kurs ya da hizmet bağlantısı eklenmez; özel ders çağrışımı yapan ifade kullanılmaz.
- Sorulara yanıt süresi taahhüt edilmez. Hakkımda › İletişim'de: "Tüm mesajlarını okuyacağım ama yanıt vermem biraz zaman alabilir." Site öğrenciye "sen" diye hitap eder; "siz" kullanılmaz.
- İletişim (07.12.2026, site sahibinin kararı): öğrenciler yardıma ihtiyaç duyduklarında site sahibine kolayca ulaşabilmeli; bunun için aynı kullanıcı adlı (artifizikcom) sosyal medya hesapları gösterilir. Soru formunda e-posta yok; e-posta adresi yalnızca Hakkımda'nın İletişim bölümünde durur. Soru formunun notu ("Gönder'e basınca e-posta uygulaman…", "mesaj kendi e-posta adresinden gider", "Ödev çözülmez", "birebir ders verilmez") bu nedenle kaldırıldı. Bunları ya da öğrencinin yardım istemesini geri çeviren, sınırlayan benzer cümleleri geri ekleme. Formun açıklamasındaki "Sık gelen sorular yeni videolara dönüşür." cümlesi de site sahibinin isteğiyle kaldırıldı.
- Sitede henüz olmayan bir içeriğe (ör. simülasyon rehberi, henüz yayımlanmamış ders notları) metinde gönderme yapılmaz; yalnızca "yakında" düğmesi kullanılabilir.
- A3 kaldırıldı (12.12.2026, site sahibinin kararı): A3 haritalar, A3 PDF ve cevap anahtarı düğmeleri, "A3 nasıl kullanılır?" bölümü, "Basılı ve dijital" rozeti ve durak panelindeki "Görev" bölümü siteden kaldırıldı. Yerine durak başına ders notları gelecek (bir video, bir ders notu, bir QR adresi). A3'ü ya da görev bölümünü geri ekleme. Ana başlık (site sahibinin kendi cümlesi, 12.12.2026): "Konuları kendi çalışma hızında, durak durak ilerleyerek öğrenebilirsin." Site sahibi emir kipindeki başlıkları sevmiyor; öğrenciye buyuran değil, ona eşlik eden bir dil kullan. TYMM terimi "öğrenme çıktısı"dır, "kazanım" kullanılmaz.
- Fizik doğruluğu en yüksek önceliktir. Birimleri kontrol et, grafiklerde eksen ve işaret kurallarını açıkça yaz (ör. "ileri yön +"), emin olmadığın bir sonucu kesinmiş gibi sunma.
- Kazanım kodları ve ifadeleri yalnızca TYMM fizik öğretim programından birebir alınır; asla tahmin edilmez. Program elinde yoksa kullanıcıdan iste.

## Gizlilik (kullanıcıların çoğu reşit olmayan öğrenciler)
- Çerez, analitik ya da izleme betiği, üçüncü taraf yazı tipi veya CDN ekleme.
- Ayrı bir "Takıldığın yeri sor" bölümü yok (07.12.2026, site sahibinin kararı): önce form, sonra ana sayfadaki bölümün tamamı, üst menüdeki ve alt bilgideki "Soru sor" bağlantıları kaldırıldı. Öğrencinin ulaşma yolu tek yerde: Hakkımda › İletişim (üst menüde "İletişim"). Harita sayfasındaki durak panelinin "Takıldın mı? Bana yaz" bağlantısı da oraya gider. Bunları geri ekleme. Siteye veri toplayan bir form ya da üçüncü taraf form servisi kullanıcının açık onayı olmadan eklenmez. `js/soru.js` ve `js/tambur.js` artık hiçbir sayfada yüklenmiyor; depoda kullanılmayan dosyalar olarak duruyor, silinebilir.
- E-posta adresi artifizik@gmail.com yalnızca `hakkimda.html` İletişim bölümündedir. iletisim@artifizik.com kullanılmaz; METUnic'in e-posta yönlendirmesi Gmail'in kimlik doğrulama kuralına takılıyor (550 5.7.26, Ekim 2026).
- Sosyal medya hesapları (sıra: YouTube, WhatsApp, Telegram, Instagram, TikTok, Spotify, X, Snapchat, Facebook; hepsi `artifizikcom`) sitede yalnızca Hakkımda › İletişim'deki sabit listede (`.hesaplar`) durur: bütün platformların adları bağlantılı haplar olarak, altında büyük puntoyla "artifizikcom" (site sahibinin tasarım isteği; hareketi azaltılmış cihazlarda da aynı görünür). Alt bilgideki hesap satırı 07.12.2026'da site sahibinin isteğiyle kaldırıldı (kalabalık görünüyordu); alt bilgide yalnızca Hakkımda, YouTube ve İletişim bağlantıları var. Bunu geri ekleme. Yalnızca düz `<a>` bağlantısı kullanılır; platformların betiği, gömülü düğmesi, akışı ya da piksel kodu eklenmez. WhatsApp bağlantısı `wa.me/artifizikcom`. Spotify bağlantısı `open.spotify.com/user/314wyvruc2jzyvw5l7new32wxpb4` (08.12.2026'da site sahibinin verdiği hesap; Spotify'da hesap kimliği değiştirilemez, profilde görünen ad artifizikcom). Paylaşım bağlantılarındaki `?si=` izleme ekini adrese yazma.
- Dönen tambur (`.tambur`, `js/tambur.js`) ana sayfadaki soru bölümüyle birlikte kaldırıldı; stilleri `css/site.css` içinde duruyor. Yeniden kullanılırsa: platform adları yazıyla gösterilir, logo kullanılmaz (X/Twitter'ın marka kuralları logonun döndürülmesini ve canlandırılmasını yasaklıyor, Instagram yalnızca kendi dosyalarının değiştirilmeden kullanılmasına izin veriyor); tambura `lang="en"` verilir (Türkçe büyük harf kuralı "TikTok"u "TİKTOK" yapıyor); "Hareketi azalt" ayarında ve JavaScript kapalıyken dönmez.
- Formlara `action="mailto:..."` ya da `http://` hedef yazma. Chrome böyle bir formu görünce adres çubuğundaki kilidi kaldırır ve siteyi "tam olarak güvenli değil" diye gösterir.
- YouTube videoları yalnızca tıkla-yükle yapısıyla gömülür (`js/harita.js`, youtube-nocookie.com). Oynat'a basılmadan YouTube'a istek gitmez.
- Bunlardan biri değişirse `hakkimda.html` içindeki Gizlilik bölümünü de güncelle.

## Dosya düzeni
- `index.html` ana sayfa; `hakkimda.html` hakkımda, iletişim ve gizlilik; `404.html` hata sayfası (kökten başlayan yollar kullanır).
- `haritalar/<harita>.html` harita sayfası (masaüstünde harita + durak paneli, telefonda durak sayfası). `<body data-harita="...">` hangi veri dosyasının kullanılacağını belirler.
- `haritalar/<harita>.js` haritanın verisi: hatlar, kontrol köşesi, duraklar (kısa ad, ad, video kimliği, kaydırmalı sayfa yolu, tahmin, yanılgı, kontrol sorusu ve cevabı; `gorev` ve `eksen` alanları 12.12.2026'dan beri gösterilmiyor).
- `js/harita.js` haritayı ve durak panelini çizer.
- `haritalar/<harita>/durak-<kimlik>.html` kaydırmalı durak sayfası (12.12.2026, site sahibinin isteğiyle; ilki Hareket grafikleri Durak 2). Çizim ortada sabit durur; öğrenci aşağı kaydırdıkça zaman ilerler, adım açıklamaları ve tablo değişir, yukarı kaydırınca geri sarar. Betik `js/kaydirmali-durak.js`, stiller `css/site.css` içindeki "Kaydırmalı durak sayfası" bölümünde. Hareketi azaltılmış cihazda ya da JavaScript kapalıyken son hâl ve bütün adımlar alt alta görünür. Veri dosyasında durağın `sayfa` alanı doluysa durak panelinde "Adım adım anlatım" bağlantısı çıkar. Durak 2'de eğim–hız ilişkisi anlatılmaz; o Durak 3'ün konusu. Durak sayfaları `site.css` ve `kaydirmali-durak.js` dosyalarını `?v=<tarih>` ekiyle yükler: GitHub Pages ve tarayıcı önbelleği birkaç dakika eski dosyayı verebiliyor, yeni sayfa da yeni stillere bağlı. Bu iki dosya değişince durak sayfalarındaki eki güncelle; Hakkımda da `site.css`'i `?v=` ekiyle yükler.
- `9-1-1/`, `10-1-3/2/`, `10-1-3/2/soru/` gibi klasörler: ders notlarındaki QR'ların açtığı kısa adresler (22.12.2026, site sahibinin kararı: öğrenme çıktısı kodu, gerekirse halka numarası, soru çözümü için `/soru`). Ders yayınlanana kadar "Bu dersi hazırlıyorum." sayfası (`css/yakinda.css`), sonra ders sayfasına yönlendirme. Adlar asla değişmez; tablo ve kurallar `KISA-ADRESLER.md`'de.
- `hg/` ve benzeri kısa kod klasörleri: basılı QR kodlarının açtığı yönlendirme sayfaları (`KISA-ADRESLER.md`).
- Ders notlarının dosya adları ve yerleri, ilk ders notu hazırlanınca belirlenecek.
- `css/site.css` bütün stiller; `fonts/` yazı tipleri ve OFL lisansları; `_config.yml` README.md, CLAUDE.md ve KISA-ADRESLER.md'nin sitede yayınlanmasını engeller.
- Dosya adlarında Türkçe karakter ve boşluk kullanma.

## Durak adresleri ve kısa adresler (QR)
- Her durağın sitedeki adresi: `haritalar/<harita>.html#durak-<kimlik>` (ör. `#durak-2`, ileri durak için `#durak-ileri`).
- Basılı materyallerdeki QR kodları bu adrese değil, kısa adrese gider: `artifizik.com/<harita kodu>/<durak>` (ör. `artifizik.com/hg/2`). `hg/2/index.html` ziyaretçiyi durağa yönlendirir.
- Basılmış bir kısa kodu, klasörünü ya da durak kimliğini asla değiştirme veya silme. Site yapısı değişirse yalnızca yönlendirme sayfasındaki hedef güncellenir. Tablo ve adımlar: `KISA-ADRESLER.md`.

## Yeni harita ekleme
1. `haritalar/hareket-grafikleri.html` ve `.js` dosyalarını yeni adla kopyala; HTML'de başlığı, iz bağlantısını ve `data-harita` değerini değiştir.
2. Veri dosyasında hatların noktalarını ve durakların x, y konumlarını gir (harita 860 × 608 piksel).
3. Ana sayfadaki "Haritalar" kartlarına yeni kartı ekle (ana sayfa artık harita veri dosyalarını yüklemiyor; soru formu kaldırıldı).
4. Haritaya bir kısa kod seç ve `KISA-ADRESLER.md`'deki adımlarla yönlendirme sayfalarını oluştur.
5. Yayından önce kontrol et: telefon genişliği, kısa adresler ve bütün bağlantılar.

## Yayından önce eksikler
- Ders notları: yayımlanınca `index.html` ve `haritalar/hareket-grafikleri.html` içindeki "Ders notları yakında" düğmelerine bağlantı verilir.
- Veri dosyasında `video` kimlikleri.
- `[Sıradaki konu]` kartları.

## Bekleyen kararlar (kendiliğinden doldurma)
- Öğretmenlere yönelik bölüm (ana sayfadaki "Öğretmen misin?" bandı, menüdeki "Öğretmenler için", Hakkımda'daki "Öğretmenler ve okullar") ve Hakkımda'daki tanıtım cümlesi 15.10.2026'da kaldırıldı. Site sahibi yeniden karar verene kadar bunları geri ekleme, yerlerine metin de yazma. Bandın stilleri `css/site.css` içinde `.ogretmen` olarak duruyor.
