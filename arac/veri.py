# Sitenin içerik verisi. arac/site.py bu dosyadan bütün sayfaları üretir.
# Öğrenme çıktısı ifadeleri TYMM fizik öğretim programından birebir alınmıştır; değiştirme.
# Kısa adlar (haritadaki istasyon adları) programdaki ifadelerden kısaltılmıştır.
# Ders adları ve adresleri KISA-ADRESLER.md ile aynıdır; adres asla değişmez.

# Hat renkleri: ünite = hat.
RENK = {
    "Fizik Bilimi ve Kariyer Keşfi": "#a8741a",
    "Kuvvet ve Hareket": "#d9651b",
    "Akışkanlar": "#1d7f8c",
    "Enerji": "#1f5fa8",
    "Elektrik": "#2f7d5b",
    "Dalgalar": "#7a4f8f",
}

# (sınıf, ünite, [(kod, kısa ad, öğrenme çıktısı, sözel mi, [ders adları])])
UNITELER = [
 (9, "Fizik Bilimi ve Kariyer Keşfi", [
  ("9-1-1", "Fizik nedir?", "Fizik biliminin tanımına yönelik tümevarımsal akıl yürütebilme", 1, ["Fizik nedir?"]),
  ("9-1-2", "Fiziğin alt dalları", "Fizik biliminin alt dallarını sınıflandırabilme", 1, ["Fiziğin alt dalları"]),
  ("9-1-3", "Fiziğe yön verenler", "Fizik bilimine katkıda bulunmuş bilim insanlarının deneyimlerini yansıtabilme", 1, ["Fiziğe yön verenler"]),
  ("9-1-4", "Fizikle kariyer", "Bilim ve teknoloji alanında faaliyet gösteren kurum veya kuruluşlarda fizik bilimi ile ilişkili kariyer olanaklarını sorgulayabilme", 1, ["Fizikle kariyer"]),
 ]),
 (9, "Kuvvet ve Hareket", [
  ("9-2-1", "Temel ve türetilmiş nicelikler", "Birimleri SI birim sisteminde verilen temel ve türetilmiş nicelikleri sınıflandırabilme", 0, ["Temel ve türetilmiş nicelikler"]),
  ("9-2-2", "Skaler ve vektörel nicelikler", "Skaler ve vektörel nicelikleri karşılaştırabilme", 0, ["Skaler ve vektörel nicelikler"]),
  ("9-2-3", "Aynı doğrultudaki vektörler", "Aynı doğrultu üzerinde yer alan farklı vektörlerin yön ve büyüklüklerine yönelik bilimsel çıkarım yapabilme", 0, ["Eşit, zıt ve gerçek sayıyla çarpılmış vektörler"]),
  ("9-2-4", "Vektörleri toplama ve ayırma", "Vektörlerin toplanmasında kullanılan uç uca ekleme ve paralelkenar yöntemi ile bileşenlerine ayırma işlemine ilişkin tümevarımsal akıl yürütebilme", 0, ["Vektörleri toplamak: uç uca ekleme", "Paralelkenar yöntemi", "Vektörü bileşenlerine ayırmak"]),
  ("9-2-5", "Dört temel kuvvet", "Doğadaki temel kuvvetleri karşılaştırabilme", 1, ["Doğadaki dört temel kuvvet"]),
  ("9-2-6", "Hareketin temel kavramları", "Hareketin temel kavramlarının tanımlarına yönelik tümevarımsal akıl yürütebilme", 0, ["Referans noktası, konum, yer değiştirme ve alınan yol", "Sürat, hız ve ivme"]),
  ("9-2-7", "Hareket türleri", "Hareket türlerini sınıflandırabilme", 1, ["Öteleme, dönme ve titreşim"]),
 ]),
 (9, "Akışkanlar", [
  ("9-3-1", "Basınç", "Basınca yönelik bilimsel çıkarımlarda bulunabilme", 0, ["Basınç neye bağlı?"]),
  ("9-3-2", "Durgun sıvılarda basınç", "Durgun sıvılarda basınca yönelik bilimsel çıkarımlarda bulunabilme", 0, ["Durgun sıvılarda basınç", "Kabın şekli önemli mi?"]),
  ("9-3-3", "Sıvı basıncı günlük hayatta", "Sıvılarda basıncın kullanıldığı günlük hayat örneklerine ilişkin sorgulama yapabilme", 1, ["Sıvı basıncıyla çalışan sistemler"]),
  ("9-3-4", "Açık hava basıncı", "Açık hava basıncına ilişkin çıkarım yapabilme", 0, ["Açık hava basıncı"]),
  ("9-3-5", "Kaldırma kuvveti", "Kaldırma kuvvetini etkileyen değişkenleri belirlemeye yönelik deney yapabilme", 0, ["Kaldırma kuvveti neye bağlı?"]),
  ("9-3-6", "Kaldırma kuvveti ve basınç", "Kaldırma kuvveti ile sıvılardaki basınca neden olan kuvvet arasındaki ilişkiye yönelik çıkarım yapabilme", 0, ["Arşimet ilkesi: kaldırma kuvveti nereden gelir?", "Yüzme, askıda kalma, batma"]),
  ("9-3-7", "Bernoulli ilkesi", "Akışkanın geçtiği borunun kesit alanı ile akışkanın sürati ve boru çeperlerine yaptığı basınç arasındaki ilişkiye yönelik tümevarımsal akıl yürütebilme", 0, ["Bernoulli ilkesi"]),
 ]),
 (9, "Enerji", [
  ("9-4-1", "İç enerji, ısı ve sıcaklık", "İç enerjinin ısı ve sıcaklık ile arasındaki ilişki hakkında tümevarımsal akıl yürütebilme", 0, ["İç enerji, ısı ve sıcaklık"]),
  ("9-4-2", "Öz ısı ve ısı sığası", "Isı, öz ısı, ısı sığası ve sıcaklık farkı arasındaki matematiksel modele ilişkin tümevarımsal akıl yürütebilme", 0, ["Öz ısı ve ısı sığası"]),
  ("9-4-3", "Hâl değişimi", "Hâl değiştirme sıcaklığında bulunan saf bir maddenin hâl değiştirmesi için alınan veya verilen ısı miktarının bağlı olduğu değişkenler hakkında bilimsel çıkarım yapabilme", 0, ["Hâl değişimi ve hâl değişim ısısı", "Isıtma eğrisi: sıcaklık-ısı grafiği"]),
  ("9-4-4", "Isıl denge", "Isıl denge durumu hakkında bilimsel gözlem yapabilme", 0, ["Isıl denge"]),
  ("9-4-5", "Isı aktarım yolları", "Isı aktarım yollarını sınıflayabilme", 0, ["Isı aktarım yolları"]),
  ("9-4-6", "Isı iletim hızı", "Günlük hayattaki deneyimlerinden yola çıkarak katı maddelerdeki ısı iletim hızını etkileyen etmenlere yönelik yansıtma yapabilme", 0, ["Katılarda ısı iletim hızı ve yalıtım"]),
 ]),
 (10, "Kuvvet ve Hareket", [
  ("10-1-1", "Sabit hızlı hareket", "Yatay doğrultuda sabit hızlı hareket ile ilgili tümevarımsal akıl yürütebilme", 0, ["Konum-zaman grafiği ve eğim", "Hız-zaman grafiği ve alan"]),
  ("10-1-2", "İvme ve hız değişimi", "İvme ve hız değişimi arasındaki ilişkiye yönelik tümevarımsal akıl yürütebilme", 0, ["İvme ve hız değişimi"]),
  ("10-1-3", "Sabit ivmeli hareket", "Yatay doğrultuda sabit ivmeyle hareket eden cisimlerin hareket grafiklerinden elde edilen matematiksel modelleri yorumlayabilme", 0, ["Hız-zaman ve ivme-zaman grafikleri", "Konum-zaman grafiği", "Grafikten grafiğe"]),
 ]),
 (10, "Enerji", [
  ("10-2-1", "İş", "Kuvvet-yer değiştirme grafiği kullanılarak iş ile ilgili tümevarımsal akıl yürütebilme", 0, ["İş: kuvvet-yer değiştirme grafiği"]),
  ("10-2-2", "İş, enerji ve güç", "İş, enerji ve güç kavramlarına ilişkin çıkarım yapabilme", 0, ["İş ve enerji: pozitif ve negatif iş", "Güç ve cihazların enerji tüketimi"]),
  ("10-2-3", "Enerji biçimleri", "Enerji biçimlerini karşılaştırabilme", 1, ["Enerji biçimleri"]),
  ("10-2-4", "Mekanik enerji", "Mekanik enerjiyi çözümleyebilme", 0, ["Kinetik ve potansiyel enerji", "Mekanik enerjinin korunumu"]),
  ("10-2-5", "Enerji kaynakları", "Yenilenebilen ve yenilenemeyen enerji kaynaklarını karşılaştırabilme", 1, ["Yenilenebilen ve yenilenemeyen enerji kaynakları"]),
 ]),
 (10, "Elektrik", [
  ("10-3-1", "Potansiyel fark, akım, direnç", "Basit elektrik devresinde potansiyel fark, elektrik akımı ve direnç kavramlarının tanımına ilişkin analojik akıl yürütebilme", 0, ["Su tesisatı benzetmesiyle potansiyel fark, akım ve direnç"]),
  ("10-3-2", "Elektrik akımı", "Elektrik yükünün hareketi üzerinden elektrik akımı kavramını çözümleyebilme", 0, ["Elektrik akımı: yük ve zaman"]),
  ("10-3-3", "Ohm Yasası", "Ohm Yasası ile ilgili tümevarımsal akıl yürütebilme", 0, ["Ohm Yasası"]),
  ("10-3-4", "Dirençlerin bağlanması", "Dirençlerin bağlanma türüne göre eşdeğer dirence ilişkin bilimsel çıkarım yapabilme", 0, ["Seri bağlı dirençler", "Paralel bağlı dirençler", "Birleşik bağlı dirençler: devreyi sadeleştirmek", "Ampermetre, voltmetre ve kısa devre"]),
  ("10-3-5", "Üreteçlerin bağlanması", "Üreteçlerin bağlanma türüne göre devreye sağladıkları potansiyel farka ilişkin bilimsel çıkarım yapabilme", 0, ["Seri ve paralel bağlı üreteçler"]),
  ("10-3-6", "Elektriğin tehlikeleri", "Elektrik akımının oluşturabileceği tehlikelere karşı alınması gereken önlemlerle ilgili bilgi toplayabilme", 1, ["Elektrik akımının tehlikeleri ve önlemler"]),
  ("10-3-7", "Topraklama", "Topraklama olayının önemini sorgulayabilme", 0, ["Topraklama"]),
 ]),
 (10, "Dalgalar", [
  ("10-4-1", "Periyodik hareketler", "Periyodik hareketlere ilişkin deneyimlerini yansıtabilme", 0, ["Periyodik hareketler: yay sarkacı ve basit sarkaç"]),
  ("10-4-2", "Dalgaların temel kavramları", "Dalgaların temel kavramlarına ilişkin operasyonel tanımlama yapabilme", 0, ["Dalganın dili: tepe, çukur, dalga boyu, genlik", "Periyot, frekans ve dalga sürati"]),
  ("10-4-3", "Dalgaları sınıflandırmak", "Dalgaları özelliklerine göre sınıflandırabilme", 1, ["Dalgaları sınıflandırmak"]),
  ("10-4-4", "Dalga sürati", "Dalgaların yayılma süratini etkileyen etmenlere ilişkin bilimsel gözleme dayalı tahmin yapabilme", 0, ["Dalga sürati ortama bağlıdır"]),
  ("10-4-5", "Yansıma ve kırılma", "Su dalgalarında yansıma ve kırılma ile ilgili tümevarımsal akıl yürütebilme", 0, ["Su dalgalarında yansıma", "Su dalgalarında kırılma"]),
  ("10-4-6", "Rezonans ve deprem", "Rezonans ve depreme ilişkin kavramlar üzerinden depremi sorgulayabilme", 1, ["Rezonans ve deprem kavramları"]),
  ("10-4-7", "Deprem modeli", "Depremle ilgili bilimsel model oluşturabilme", 1, ["Depremle ilgili model"]),
 ]),
]

# ARAMA: Google'da ve tarayıcı sekmesinde görünen ders başlığı. Dersin adı tek başına konuyu söylemiyorsa
# buraya öğrencinin arayacağı, kendi başına anlaşılan bir başlık yazılır; parantez kullanılmaz (site sahibi, 26.12.2026).
# Burada olmayan ders kendi adını kullanır. Sayfadaki görünen ad değişmez.
ARAMA = {
 "9-2-4/2": "Paralelkenar Yöntemiyle Vektör Toplama",
 "9-3-2/2": "Sıvı Basıncı Kabın Şekline Bağlı mı?",
 "10-1-1/1": "Sabit Hızlı Harekette Konum-Zaman Grafiği ve Eğim",
 "10-1-1/2": "Sabit Hızlı Harekette Hız-Zaman Grafiği ve Alan",
 "10-1-3/1": "Sabit İvmeli Harekette Hız-Zaman ve İvme-Zaman Grafikleri",
 "10-1-3/2": "Sabit İvmeli Harekette Konum-Zaman Grafiği",
 "10-1-3/3": "Hareket Grafiklerini Birbirine Dönüştürme",
}

# YAYIN: bir dersin parçası Sercan onayladıkça buraya yazılır. Anahtar ders adresidir.
#   "video": ders videosunun YouTube kimliği (watch?v= sonrası 11 karakter)
#   "soru":  soru çözümü videosunun YouTube kimliği
#   "not":   ders notu PDF'inin notlar/ klasöründeki dosya adı
#   "soru_not": soru çözümü PDF'inin notlar/ klasöründeki dosya adı (indirme düğmesi ders ve soru çözümü sayfasında çıkar)
# Boş bırakılan parça sitede "hazırlıyorum" olarak görünür.
# Örnek: "9-1-1": {"video": "AbCdEfGhIjK", "not": "arti-fizik-fizik-nedir-ders-notu.pdf"},
YAYIN = {
 # 9. sınıf, Fizik Bilimi ve Kariyer Keşfi (sözel; soru çözümü videosu yok).
 "9-1-1": {"video": "VQZYQm5K-ug", "not": "arti-fizik-fizik-nedir-ders-notu.pdf"},
 "9-1-2": {"video": "Rf1yqNaiALg", "not": "arti-fizik-fizigin-alt-dallari-ders-notu.pdf"},
 "9-1-3": {"video": "FbxwifwYCMQ", "not": "arti-fizik-fizige-yon-verenler-ders-notu.pdf"},
 "9-1-4": {"video": "0pohf2zCMzw", "not": "arti-fizik-fizikle-kariyer-ders-notu.pdf"},
 "9-2-1": {"video": "aNojUfc5gVE", "soru": "7GfxcvUYVbQ", "not": "arti-fizik-temel-ve-turetilmis-nicelikler-ders-notu.pdf", "soru_not": "arti-fizik-temel-ve-turetilmis-nicelikler-soru-cozumu.pdf"},
 "9-2-2": {"video": "mfZ0olGsVqg", "soru": "dmLW0vTqHZs", "not": "arti-fizik-skaler-ve-vektorel-nicelikler-ders-notu.pdf", "soru_not": "arti-fizik-skaler-ve-vektorel-nicelikler-soru-cozumu.pdf"},
 "9-2-3": {"video": "uW19kYzW_i8", "soru": "SH2E7xtYTwo", "not": "arti-fizik-esit-zit-ve-carpilmis-vektorler-ders-notu.pdf", "soru_not": "arti-fizik-esit-zit-ve-carpilmis-vektorler-soru-cozumu.pdf"},
 "9-2-4/1": {"video": "OJHGFWu_mKU", "soru": "j1QCaMFd6_8", "not": "arti-fizik-vektorlerin-toplanmasi-uc-uca-ekleme-ders-notu.pdf", "soru_not": "arti-fizik-vektorlerin-toplanmasi-uc-uca-ekleme-soru-cozumu.pdf"},
 "9-2-4/2": {"video": "DNQoXVB__kk", "soru": "7rjeYhvmT-U", "not": "arti-fizik-vektorlerin-toplanmasi-paralelkenar-yontemi-ders-notu.pdf", "soru_not": "arti-fizik-vektorlerin-toplanmasi-paralelkenar-yontemi-soru-cozumu.pdf"},
 "9-2-4/3": {"video": "Y_8xaDICS3I", "soru": "GS4bTiSJrfU", "not": "arti-fizik-vektorlerin-bilesenlerine-ayrilmasi-ders-notu.pdf", "soru_not": "arti-fizik-vektorlerin-bilesenlerine-ayrilmasi-soru-cozumu.pdf"},
 "9-2-5": {"video": "zPnUF_1yrh8", "not": "arti-fizik-dogadaki-dort-temel-kuvvet-ders-notu.pdf"},
 "9-2-6/1": {"video": "ygZyKgSedYg", "soru": "VE149W3t5GE", "not": "arti-fizik-referans-noktasi-konum-yer-degistirme-alinan-yol-ders-notu.pdf", "soru_not": "arti-fizik-referans-noktasi-konum-yer-degistirme-alinan-yol-soru-cozumu.pdf"},
 "9-2-6/2": {"video": "4VyQ1j98iwQ", "soru": "hR4f1LIh-aE", "not": "arti-fizik-surat-hiz-ivme-ders-notu.pdf", "soru_not": "arti-fizik-surat-hiz-ivme-soru-cozumu.pdf"},
 "9-2-7": {"video": "JAAOf4r2mUo", "not": "arti-fizik-oteleme-donme-ve-titresim-ders-notu.pdf"},
 # 10. sınıf, Kuvvet ve Hareket
 "10-1-1/1": {"video": "5rLzURy0EzY", "soru": "AazlZ5qWrT8", "not": "arti-fizik-konum-zaman-grafigi-ve-egim-ders-notu.pdf", "soru_not": "arti-fizik-konum-zaman-grafigi-ve-egim-soru-cozumu.pdf"},
 "10-1-1/2": {"video": "eoVYmIKgTMw", "soru": "-Kdek6m1bnE", "not": "arti-fizik-hiz-zaman-grafigi-ve-alan-ders-notu.pdf", "soru_not": "arti-fizik-hiz-zaman-grafigi-ve-alan-soru-cozumu.pdf"},
 "10-1-2": {"video": "j_9jFt-WD3g", "soru": "Wd_plJZUvnk", "not": "arti-fizik-ivme-ve-hiz-degisimi-ders-notu.pdf", "soru_not": "arti-fizik-ivme-ve-hiz-degisimi-soru-cozumu.pdf"},
 "10-1-3/1": {"video": "q3RG8Ph0K0E", "soru": "JDLoACOboKQ", "not": "arti-fizik-hiz-zaman-ve-ivme-zaman-grafikleri-ders-notu.pdf", "soru_not": "arti-fizik-hiz-zaman-ve-ivme-zaman-grafikleri-soru-cozumu.pdf"},
 "10-1-3/2": {"video": "JHnYVXOQivU", "soru": "-nkdGqQSqQU", "not": "arti-fizik-konum-zaman-grafigi-ders-notu.pdf", "soru_not": "arti-fizik-konum-zaman-grafigi-soru-cozumu.pdf"},
 "10-1-3/3": {"video": "q24gy6Mejos", "soru": "awYsD3nYUr4", "not": "arti-fizik-grafikten-grafige-ders-notu.pdf", "soru_not": "arti-fizik-grafikten-grafige-soru-cozumu.pdf"},
 "10-2-1": {"video": "bP9CVGtpEVU", "soru": "tGy14dC0se8", "not": "arti-fizik-is-kuvvet-yer-degistirme-grafigi-ders-notu.pdf", "soru_not": "arti-fizik-is-kuvvet-yer-degistirme-grafigi-soru-cozumu.pdf"},
 "10-2-2/1": {"video": "MIRoduXsHbs", "soru": "u0wwLT1hyys", "not": "arti-fizik-is-ve-enerji-pozitif-ve-negatif-is-ders-notu.pdf", "soru_not": "arti-fizik-is-ve-enerji-pozitif-ve-negatif-is-soru-cozumu.pdf"},
 "10-2-2/2": {"video": "XDwNZLsX9io", "soru": "4y-Bjk2fL20", "not": "arti-fizik-guc-ve-cihazlarin-enerji-tuketimi-ders-notu.pdf", "soru_not": "arti-fizik-guc-ve-cihazlarin-enerji-tuketimi-soru-cozumu.pdf"},
 "10-2-3": {"video": "k9gLBpz1_5o", "not": "arti-fizik-enerji-bicimleri-ders-notu.pdf"},
 "10-2-4/1": {"video": "kezhuKPhbxM", "soru": "iRQmBuB34Lc", "not": "arti-fizik-kinetik-ve-potansiyel-enerji-ders-notu.pdf", "soru_not": "arti-fizik-kinetik-ve-potansiyel-enerji-soru-cozumu.pdf"},
 "10-2-4/2": {"video": "yXYvsqUakAo", "soru": "V0OwuJk4BAI", "not": "arti-fizik-mekanik-enerjinin-korunumu-ders-notu.pdf", "soru_not": "arti-fizik-mekanik-enerjinin-korunumu-soru-cozumu.pdf"},
 "10-2-5": {"video": "V_1025", "not": "arti-fizik-enerji-kaynaklari-ders-notu.pdf"},
}
