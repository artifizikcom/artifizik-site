# Ana sayfada kaydırdıkça açılan defterin örnek sayfaları.
# Metinler ve çizimler dersin ders notundandır; ders notu değişirse burayı da güncelle.
# Yalnız yayındaki dersler yazılır (site.py kapalı dersin sayfasını atlar). Sayfa sayısı çift olmalı.
# Sıra: sol sayfa, sağ sayfa, sol, sağ... Telefonda yalnız sağ sayfalar görünür.
# (sınıf, ders adresi, başlık, [çizim dosyaları: arac/ornek/], metin, çizim altı notu)
ORNEKLER = [
 (9, "9-1-1", "Gitarın teli: fizik ve müzik", ["gitar"],
  "Gitarın bir teline vurduğunda tel titreşir. Titreşen tel çevresindeki havayı da titreştirir; bu titreşim kulağına ses olarak ulaşır.", ""),
 (9, "9-1-1", "Ay ve uydular: fizik ve astronomi", ["ay"],
  "Ay, Dünya'nın çevresinde dolanıyor ve uzaya savrulmuyor. Onu yörüngesinde tutan, Dünya ile Ay arasındaki kütle çekim kuvvetidir.",
  "Yörünge gerçekte çembere çok yakın bir elipstir."),
 (9, "9-1-2", "Atılan top ve asma köprü: mekanik", ["mekanik-1", "mekanik-2"],
  "Potaya attığın top havada eğri bir yol çizer. Asma köprü ise yerinde durur, çünkü üzerindeki kuvvetler dengededir. Biri hareket ediyor, diğeri duruyor; ikisini de kuvvetlerle açıklarız.", ""),
 (9, "9-1-2", "Ayna ve sudaki kalem: optik", ["optik-1", "optik-2"],
  "Aynada kendini görürsün, çünkü ışık aynadan yansıyıp gözüne gelir. Su dolu bardaktaki kalem kırık görünür, çünkü ışık sudan havaya geçerken doğrultu değiştirir.", ""),
 (9, "9-1-3", "Hazini: titizlikle ölçtü", ["hazini-1", "hazini-2"],
  "Altına gümüş karıştırılmış bir parça havada saf altınla dengede dursa bile suda hafif kalır; çünkü hacmi daha büyüktür ve su onu daha çok kaldırır.", ""),
 (9, "9-1-3", "Newton: olasılıkları tek tek eledi", ["newton-1"],
  "O dönemde birçok kişi, prizmanın beyaz ışığı boyadığını düşünüyordu. Newton ayrılan renklerden birini ikinci prizmadan geçirdi; renk değişmedi. Renkleri prizma eklemiyordu, beyaz ışık zaten farklı renklerden oluşuyordu.", ""),
 (9, "9-1-4", "MTA: yer altını kazmadan araştırmak", ["mta-1"],
  "Yoğunluğu çevresinden büyük bir cevher, üstündeki noktada yer çekimi ivmesini çok az artırır. Demir cevheri Dünya'nın manyetik alanını da yerel olarak değiştirir.", ""),
 (9, "9-1-4", "ASELSAN: karanlıkta görmek", ["aselsan-1", "aselsan-2"],
  "Vücudumuzun yaydığı ışınım kızılötesidir; gözümüz bunu görmez. Termal kamera bu ışınımı mercekle toplar, dedektörle ölçer ve görüntüye çevirir.", ""),
]
