# Plan: düşük uçtaki artış hastalık ya da zayıflıkla mı açıklanıyor?

Yazılma: 14.12.2026, sağlık değişkenleri ürik asitle birlikte hiç modele konmadan önce. Bu dosya ve kod analizden sonra değiştirilmez.

## Bu planın sınırı

Bu bir **sağlamlık kontrolüdür, yeni bir doğrulama testi değildir.** Üç veride de düşük uçtaki artış önceden biliniyor (eğim +0,60; +1,03; NHANES III'te kayıtlı testle doğrulandı). Plan OSF'ye kaydedilmedi, yalnız burada SHA-256 ile mühürlendi. Makalede de böyle yazılacak.

Plan yazılmadan önce bakılanlar: sağlık değişkenlerinin kodları, eksikleri ve C vitamini gruplarına göre dağılımı (`sonuc_saglik_ornek.txt`). Ürik asit bu adımda okunmadı. Kod uydurma ürik asitle sınandı (`sonuc_saglik_sahte.txt`). Daha önceki denemelerden bilinenler: tek günlük şeker, enerji ve protein (H3), HbA1c (H4) ve CRP katmanları (H5) artışı kaldırmadı. Kol çevresi ve kreatinin denendi (K4a), artış kaldı.

## Soru

Olası itiraz: C vitamini düşük olanlar daha hasta, daha zayıf ve daha kötü besleniyor; bu durum ürik asidi de düşürüyor. Doğruysa hastalık ve zayıflık ölçümleri modele girince düşük uçtaki artış büyük ölçüde kaybolmalı, sağlıklı kişilerde ise görülmemeli.

## Veri

NHANES 2003-2006, 2017-2018 ve NHANES III (1988-1994); örneklem kuralları önceki analizlerle aynı. Yeni değişkenlerden biri eksikse kişi çıkarılır, eski model de aynı kişilerde yeniden kurulur. "Bilmiyorum" yanıtı eksik sayılır.

## Modeller

Hepsinde ölçü aynı: C vitamini 0,4 mg/dL'nin altındayken ürik asidin eğimi (parçalı doğrusal, kırılma 0,4 ve 1,2).

- **M0:** eski model (yaş, cinsiyet, etnik köken, gelir, BMI, eGFR, kotinin, alkol).
- **M1 (birincil):** M0 + serum albümini, log CRP, kişinin kendi sağlık değerlendirmesi (5 basamak), son bir yılda hastane yatışı, diyabet, kalp hastalığı, inme, kanser (yalnız deri kanseri hariç), süregen akciğer hastalığı, karaciğer hastalığı (NHANES III'te sorulmamış), en yüksek kiloya göre kayıp (%5-10, %10-20, %20 ve üstü).
- **M2:** M1 + enerji, protein, toplam kolesterol, kol çevresi.
- **R (yalnız sağlıklılar):** M0; sağlığı iyi ve üstü, yukarıdaki hastalıkların hiçbiri yok, hastane yatışı yok, albümin ≥ 3,5 g/dL, CRP ≤ 1 mg/dL, kilo kaybı < %10, eGFR ≥ 60.
- **M0i, M1i:** idrar söktürücü, ürik asit ilacı ya da losartan kullananlar hariç. NHANES III'te ilaç dosyası elde olmadığı için gut tanısı ya da tansiyon ilacı olanlar çıkarılır.
- **Ayrıştırma:** yalnız albümin; albümin dışındaki her şey.

Üç verinin sonucu, M0'ın ters varyans ağırlıklarıyla birleştirilir. Karşılaştırılan modele aynı ağırlıklar uygulanır.

## Karar kuralı (birleşik düşük uç eğimi)

Küçülme = 1 − M1 / M0.

| Karar | Koşul | Makaleye etkisi |
|---|---|---|
| KALIYOR | M1'in %95 alt sınırı > 0 ve küçülme < %50 | Sağlamlık kontrolü olarak eklenir |
| KISMEN | Koşullardan yalnız biri sağlanıyor | Ana sınırlılık olarak yazılır |
| AÇIKLANIYOR | Alt sınır ≤ 0 ve küçülme ≥ %50 | Ana mesaj değişir: artış büyük olasılıkla hastalığın izi |

İkincil karar (R): alt sınır > 0 ise "sağlıklılarda da var"; değilse ve eğim M0'ın yarısından büyükse "yön aynı, kesin değil"; ikisi de değilse "sağlıklılarda görülmüyor".

Öteki modeller bilgi içindir, kararı değiştirmez. Hepsi sonuç ne olursa olsun raporlanır. Yüksek uç da raporlanır, karara girmez.

## Önceden kabul edilen sınırlar

- Yalnız ölçülmüş hastalık ve zayıflık sınanıyor; ölçülmemiş olan kalır.
- Hastalık soruları kişinin beyanı.
- Albümin hem beslenmeyi hem iltihabı hem de kanın sulanmasını yansıtır; fazla düzeltme olabilir. Bu, itirazın lehine bir yanlılıktır.
