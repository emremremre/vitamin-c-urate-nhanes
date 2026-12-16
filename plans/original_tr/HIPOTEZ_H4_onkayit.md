# Ön kayıt H4: Düşük C vitamini ucundaki pozitif eğim ve kan şekeri

Yazılma: 11.12.2026. HbA1c dosyaları indirilmeden önce. Bu dosya sonradan değiştirilmez.

## Neden bu hipotez

Deneme 1 ve 2'de (`SONUC_tekrar.md`, `SONUC_H3.md`) serum C vitamini çok düşükken (< 0,4 mg/dL) ürik asitle ilişki pozitif çıktı. Diyet (şeker, enerji, protein) bunu açıklamadı (birleşik eğim +0,87, p = 0,0004).

## Hipotez H4

Kontrolsüz diyabet iki yoldan bu deseni üretiyor:
- Kan şekeri böbrek eşiğini aşınca idrara şeker kaçar ve ürik asidin idrarla atılımı artar. Kötü kontrollü diyabette ürik asit düşüktür.
- Yüksek kan şekeri kandaki C vitaminini düşürür.

Böylece kan şekeri çok yüksek olanlar hem düşük C vitamini hem düşük ürik asit grubunda toplanır.

Önsel beklenti (yazarken): düşük-orta. Düşük C vitamini grubunda kontrolsüz diyabetlilerin payı eğimin tamamını açıklayacak kadar büyük olmayabilir.

## Veri

- NHANES 2003-2004, 2005-2006, 2017-2018 birlikte, deneme 1'deki dışlama ölçütleriyle. Ek olarak HbA1c ölçülmüş olmalı.
- HbA1c dosyaları: L10_C, GHB_D, GHB_J (değişken LBXGH, %).
- İki küme (2017-18 ve 2003-06) ayrıca raporlanır.

## Modeller

- **M0:** deneme 1'in parçalı modeli (C vitamini kırılma noktaları 0,4 ve 1,2 mg/dL, aynı düzeltmeler), H4 örnekleminde yeniden kurulur.
- **M2a:** M0 + HbA1c parçalı terimi (kırılma noktaları 5,7, 6,5 ve 8,0 %).
- **M2b:** M0, HbA1c ≥ 6,5 olanlar çıkarılarak.

## Öngörüler

- **Q1 (ön şart):** HbA1c ≥ 6,5 olanların payı düşük C vitamini bölgesinde orta bölgeden daha fazladır.
- **Q2 (ön şart):** M2a'da HbA1c 8,0'in üstünde ürik asitle ilişki negatiftir (eğimin %95 güven aralığı sıfırın altında).
- **Q3 (ana öngörü):** Düşük C vitamini bölgesinin eğimi M0'a göre M2a'da en az %50 küçülür.
- **Q4 (ana öngörü):** Düşük C vitamini bölgesinin eğimi M0'a göre M2b'de en az %50 küçülür.

## Karar ölçütleri

- **H4 desteklenir:** birleşik veride Q3 ve Q4 birlikte tutar, ve küçülme iki kümede de aynı yöndedir.
- **Kısmen desteklenir:** küçülme %25-50 arasında, ya da Q3 ve Q4'ten yalnız biri tutar.
- **Çürür:** küçülme her iki modelde de %25'in altında.
- Q1 ya da Q2 tutmazsa, H4'ün öne sürdüğü mekanizma bu veride çalışmıyor demektir. Bu durum Q3 ve Q4 sonucundan bağımsız olarak raporlanır.

## Bilinen sınırlar

- HbA1c son 2-3 ayın ortalamasıdır. İdrara şeker kaçması anlık kan şekerine bağlıdır.
- Diyabet ilaçları (özellikle idrarla şeker attıran SGLT2 grubu, 2017-2018'de kullanılıyordu) ürik asidi ayrıca düşürür. İlaç kullanımı bu denemede düzeltilmedi.
- Kesitsel veri.
