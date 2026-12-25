# Kısa adresler (basılı QR kodları)

Basılı materyallerdeki (daha önce basılan A3 föyler, ileride ders notları) QR kodları sitenin iç adreslerine değil, kısa adreslere gider. Kısa adres küçük bir yönlendirme sayfasıdır ve ziyaretçiyi ilgili derse ya da haritadaki durağa götürür. Site yapısı değişse bile basılı kâğıtlar çalışmaya devam eder.

**Kural:** Bir kısa kod bir kez basıldıktan sonra asla değiştirilmez ve silinmez. Site yapısı değişirse yalnızca yönlendirme sayfasındaki hedef adres güncellenir.

Her adres aynı adlı klasördeki `index.html` dosyasıdır (ör. `9-1-1/index.html`, `hg/2/index.html`).

## Ders adresleri (ders notlarındaki QR'lar)

Karar: 22.12.2026, site sahibi. Adres, dersin öğrenme çıktısı kodundan gelir.

| Biçim | Ne zaman |
|---|---|
| artifizik.com/9-1-1 | Çıktı tek dersse yalnızca kod |
| artifizik.com/10-1-3/2 | Çıktı birden çok dersse kod ve halka numarası |
| sonuna /soru | Dersin soru çözümü videosu (sözel derslerde yok) |

- Ders notundaki video QR'ları doğrudan videoyu açar (25.12.2026, site sahibinin isteği): ders videosu `https://artifizik.com/<ders adresi>/video`, soru çözümü `https://artifizik.com/<ders adresi>/soru/video`. Bu sayfalar YouTube'a yönlendirir; QR'a YouTube adresi yazılmaz, böylece video yeniden yüklenince basılı not değişmez. Video herkese açılmadıysa dersin "hazırlıyorum" sayfası gelir. Bu sayfaları `arac/site.py`, `veri.py`'deki YAYIN'dan üretir; gizli video adresi depoya yazılmaz.
- "Sonraki ders" QR'ı dersin sayfasına gider: `https://artifizik.com/<ders adresi>`. Tablodaki adreslerin hepsi çalışmaya devam eder (25.12.2026'dan önceki notların QR'ları).
- Ders yayınlanana kadar adreste dersin adını ve "Bu dersi hazırlıyorum." cümlesini gösteren sayfa durur (stili `css/yakinda.css`). Ders sayfası yayınlanınca bu dosya, `hg/2/index.html` örneğindeki gibi yönlendirmeye çevrilir.
- Dersin adı ya da sırası değişirse adres değişmez; ad değişirse bekleme sayfasındaki başlık güncellenir.
- Çıktıya yeni ders eklenirse boştaki sıradaki numarayı alır (tek dersli 9-1-1'e eklenen ders: 9-1-1/2). Kullanılmış numara başka derse verilmez.
- MEB çıktı kodlarını değiştirirse eski adresler olduğu gibi kalır.

Aşağıdaki adreslerin başında `artifizik.com/` vardır.

### 9. Sınıf, Fizik Bilimi ve Kariyer Keşfi Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Fizik nedir? | 9-1-1 | yok |
| Fiziğin alt dalları | 9-1-2 | yok |
| Fiziğe yön verenler | 9-1-3 | yok |
| Fizikle kariyer | 9-1-4 | yok |

### 9. Sınıf, Kuvvet ve Hareket Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Temel ve türetilmiş nicelikler | 9-2-1 | 9-2-1/soru |
| Skaler ve vektörel nicelikler | 9-2-2 | 9-2-2/soru |
| Eşit, zıt ve gerçek sayıyla çarpılmış vektörler | 9-2-3 | 9-2-3/soru |
| Vektörleri toplamak: uç uca ekleme | 9-2-4/1 | 9-2-4/1/soru |
| Paralelkenar yöntemi | 9-2-4/2 | 9-2-4/2/soru |
| Vektörü bileşenlerine ayırmak | 9-2-4/3 | 9-2-4/3/soru |
| Doğadaki dört temel kuvvet | 9-2-5 | yok |
| Referans noktası, konum, yer değiştirme ve alınan yol | 9-2-6/1 | 9-2-6/1/soru |
| Sürat, hız ve ivme | 9-2-6/2 | 9-2-6/2/soru |
| Öteleme, dönme ve titreşim | 9-2-7 | yok |

### 9. Sınıf, Akışkanlar Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Basınç neye bağlı? | 9-3-1 | 9-3-1/soru |
| Durgun sıvılarda basınç | 9-3-2/1 | 9-3-2/1/soru |
| Kabın şekli önemli mi? | 9-3-2/2 | 9-3-2/2/soru |
| Sıvı basıncıyla çalışan sistemler | 9-3-3 | yok |
| Açık hava basıncı | 9-3-4 | 9-3-4/soru |
| Kaldırma kuvveti neye bağlı? | 9-3-5 | 9-3-5/soru |
| Arşimet ilkesi: kaldırma kuvveti nereden gelir? | 9-3-6/1 | 9-3-6/1/soru |
| Yüzme, askıda kalma, batma | 9-3-6/2 | 9-3-6/2/soru |
| Bernoulli ilkesi | 9-3-7 | 9-3-7/soru |

### 9. Sınıf, Enerji Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| İç enerji, ısı ve sıcaklık | 9-4-1 | 9-4-1/soru |
| Öz ısı ve ısı sığası | 9-4-2 | 9-4-2/soru |
| Hâl değişimi ve hâl değişim ısısı | 9-4-3/1 | 9-4-3/1/soru |
| Isıtma eğrisi: sıcaklık-ısı grafiği | 9-4-3/2 | 9-4-3/2/soru |
| Isıl denge | 9-4-4 | 9-4-4/soru |
| Isı aktarım yolları | 9-4-5 | 9-4-5/soru |
| Katılarda ısı iletim hızı ve yalıtım | 9-4-6 | 9-4-6/soru |

### 10. Sınıf, Kuvvet ve Hareket Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Konum-zaman grafiği ve eğim | 10-1-1/1 | 10-1-1/1/soru |
| Hız-zaman grafiği ve alan | 10-1-1/2 | 10-1-1/2/soru |
| İvme ve hız değişimi | 10-1-2 | 10-1-2/soru |
| Hız-zaman ve ivme-zaman grafikleri | 10-1-3/1 | 10-1-3/1/soru |
| Konum-zaman grafiği | 10-1-3/2 | 10-1-3/2/soru |
| Grafikten grafiğe | 10-1-3/3 | 10-1-3/3/soru |

### 10. Sınıf, Enerji Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| İş: kuvvet-yer değiştirme grafiği | 10-2-1 | 10-2-1/soru |
| İş ve enerji: pozitif ve negatif iş | 10-2-2/1 | 10-2-2/1/soru |
| Güç ve cihazların enerji tüketimi | 10-2-2/2 | 10-2-2/2/soru |
| Enerji biçimleri | 10-2-3 | yok |
| Kinetik ve potansiyel enerji | 10-2-4/1 | 10-2-4/1/soru |
| Mekanik enerjinin korunumu | 10-2-4/2 | 10-2-4/2/soru |
| Yenilenebilen ve yenilenemeyen enerji kaynakları | 10-2-5 | yok |

### 10. Sınıf, Elektrik Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Su tesisatı benzetmesiyle potansiyel fark, akım ve direnç | 10-3-1 | 10-3-1/soru |
| Elektrik akımı: yük ve zaman | 10-3-2 | 10-3-2/soru |
| Ohm Yasası | 10-3-3 | 10-3-3/soru |
| Seri bağlı dirençler | 10-3-4/1 | 10-3-4/1/soru |
| Paralel bağlı dirençler | 10-3-4/2 | 10-3-4/2/soru |
| Birleşik bağlı dirençler: devreyi sadeleştirmek | 10-3-4/3 | 10-3-4/3/soru |
| Ampermetre, voltmetre ve kısa devre | 10-3-4/4 | 10-3-4/4/soru |
| Seri ve paralel bağlı üreteçler | 10-3-5 | 10-3-5/soru |
| Elektrik akımının tehlikeleri ve önlemler | 10-3-6 | yok |
| Topraklama | 10-3-7 | 10-3-7/soru |

### 10. Sınıf, Dalgalar Ünitesi

| Ders | Ders adresi | Soru çözümü adresi |
|---|---|---|
| Periyodik hareketler: yay sarkacı ve basit sarkaç | 10-4-1 | 10-4-1/soru |
| Dalganın dili: tepe, çukur, dalga boyu, genlik | 10-4-2/1 | 10-4-2/1/soru |
| Periyot, frekans ve dalga sürati | 10-4-2/2 | 10-4-2/2/soru |
| Dalgaları sınıflandırmak | 10-4-3 | yok |
| Dalga sürati ortama bağlıdır | 10-4-4 | 10-4-4/soru |
| Su dalgalarında yansıma | 10-4-5/1 | 10-4-5/1/soru |
| Su dalgalarında kırılma | 10-4-5/2 | 10-4-5/2/soru |
| Rezonans ve deprem kavramları | 10-4-6 | yok |
| Depremle ilgili model | 10-4-7 | yok |

## Harita kodları (eski düzen)

| Kod | Harita |
|---|---|
| hg | Hareket grafikleri |

## Hareket grafikleri (hg)

| Kısa adres | Hedef |
|---|---|
| artifizik.com/hg | /haritalar/hareket-grafikleri.html |
| artifizik.com/hg/1 | /haritalar/hareket-grafikleri.html#durak-1 |
| artifizik.com/hg/2 | /haritalar/hareket-grafikleri.html#durak-2 |
| artifizik.com/hg/3 | /haritalar/hareket-grafikleri.html#durak-3 |
| artifizik.com/hg/4 | /haritalar/hareket-grafikleri.html#durak-4 |
| artifizik.com/hg/5 | /haritalar/hareket-grafikleri.html#durak-5 |
| artifizik.com/hg/6 | /haritalar/hareket-grafikleri.html#durak-6 |
| artifizik.com/hg/ileri | /haritalar/hareket-grafikleri.html#durak-ileri |

QR kodu üretilmiş ve basılmış olanlar: `hg/2` ve `hg/3` (Konum-zaman grafiği A3 ders takip föyü, Ekim 2026). A3'ler 12.12.2026'da siteden kaldırıldı ama bu basılı föyler hâlâ kullanılıyor olabilir; bu adresler korunur.

## Yeni harita eklerken

1. Yeni bir kod seç: iki ya da üç küçük harf, Türkçe karakter yok. Yukarıdaki tabloya ekle.
2. `hg` klasöründeki sayfaları örnek alarak `<kod>/index.html` ve her durak için `<kod>/<durak>/index.html` oluştur. Yalnızca başlığı ve hedef adresi değiştir.
3. Baskıdan önce her QR'ı telefonla okut ve doğru durağa gittiğini kontrol et.
