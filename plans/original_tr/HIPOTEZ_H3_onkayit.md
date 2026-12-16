# Ön kayıt H3: C vitamininin kaynağı ve ürik asit

Yazılma: 11.12.2026. Diyet ayrıntı dosyaları (DR1IFF) ve takviye dosyaları indirilmeden, literatür taranmadan önce.
Bu dosya sonradan değiştirilmez.

## Neden bu hipotez

Deneme 1'de (`SONUC_tekrar.md`) serum C vitamini ile ürik asit arasında iki veri setinde de ters U şekli görüldü:
- Çok düşük bölgede (< 0,4 mg/dL) C vitamini arttıkça ürik asit **artıyor**.
- Yüksek bölgede (> 1,2 mg/dL) C vitamini arttıkça ürik asit **azalıyor**.

## Hipotez H3

C vitamininin iki ana kaynağı farklı yan yük taşır:
- **Meyve ve meyve suyu** C vitaminiyle birlikte fruktoz getirir. Fruktoz ürik asidi yükseltir. Düşük bölgedeki pozitif eğim bu yan yükten kaynaklanır.
- **Takviye** fruktoz taşımaz. Yüksek bölgedeki düşüş C vitamininin kendi etkisidir ve takviye kullananlarda daha belirgindir.

## Veri

- NHANES 2003-2004, 2005-2006, 2017-2018 birlikte (ağırlıklar 3'e bölünür, döngü sabit terimleri modelde). Ayrıca iki küme (2017-18 ve 2003-06) ayrı ayrı raporlanır.
- Dışlama ölçütleri deneme 1 ile aynı. Ek olarak 1. gün diyet kaydı güvenilir olmalı (DR1DRSTZ = 1).

## Yeni değişkenler

- **Meyve ve meyve suyu şekeri (g/gün):** 1. gün besin kaydında (DR1IFF) besin kodu 6 ile başlayan kalemlerin şeker toplamı (DR1ISUGR). USDA kodlamasında 6 meyve grubudur ve meyve sularını da içerir.
- **Diğer şeker (g/gün):** toplam şeker (DR1TSUGR) eksi meyve ve meyve suyu şekeri.
- **Enerji (kcal/gün)** ve **protein (g/gün):** DR1TOT.
- **Takviye kullanıcısı:** son 30 günde herhangi bir besin takviyesi kullanmış. 2003-2006'da DSQ1 dosyalarından, 2017-2018'de DSQTOT dosyasından. İkincil tanım (yalnız 2017-2018): takviyeden C vitamini alımı > 0.

## Modeller

- **M0:** deneme 1'in parçalı modeli (kırılma 0,4 ve 1,2 mg/dL, aynı düzeltmeler), H3 örnekleminde yeniden kurulur.
- **M1:** M0 + meyve ve meyve suyu şekeri + diğer şeker + enerji + protein.
- Varyans: anket tasarımına göre, deneme 1'deki kodla aynı yöntem.

## Öngörüler

- **P0 (betimsel):** Takviye kullananların payı yüksek bölgede düşük bölgeden fazladır.
- **P1 (mekanizma ön şartı):** Düşük bölgede (< 0,4) serum C vitamini, meyve ve meyve suyu şekeri ile pozitif ilişkilidir.
- **P2 (ana öngörü):** Düşük bölge eğimi M0'dan M1'e en az **%50 küçülür** ve M1'de güven aralığı sıfırı içerir.
- **P3:** M1'de meyve ve meyve suyu şekerinin ürik asitle ilişkisi pozitiftir ve güven aralığı sıfırı içermez.
- **P4 (takviye tarafı):** Yüksek bölgede (> 1,2) C vitamini eğimi takviye kullananlarda kullanmayanlardan daha negatiftir (etkileşim p < 0,05). Bu bölgede takviye kullanmayan kişi sayısı 200'ün altındaysa P4 "yetersiz güç" olarak raporlanır.

## Karar ölçütleri

- **H3'ün meyve tarafı desteklenir:** P2 ve P3 birlikte tutar, ve küçülmenin yönü iki veri kümesinde de aynıdır.
- **Kısmen desteklenir:** küçülme %25-50 arasında, ya da P2 ve P3'ten yalnız biri tutar.
- **Çürür:** küçülme %25'in altında ya da eğim büyür, ya da P3'te katsayı sıfır veya negatif.
- **Takviye tarafı** P4'e göre ayrıca değerlendirilir.

## Keşif niteliğindeki ek analiz (karar ölçütü değil)

Meyve şekeri ikiye ayrılır: meyve suyu (kod 612 ve 64 ile başlayanlar) ve bütün meyve (6 ile başlayan diğerleri). Literatürde meyve suyunun ürik asidi bütün meyveden daha çok yükselttiği bildiriliyor, ama bu ayrım H3'ün kararına girmez.

## Bilinen sınırlar

- Tek günlük besin kaydı kişinin olağan beslenmesini zayıf ölçer. Bu, düzeltmenin etkisini olduğundan küçük gösterebilir (P2'nin tutmama olasılığını artırır).
- Besin kaydında fruktoz ayrı ölçülmüyor. Toplam şeker ve meyve kaynaklı şeker vekil olarak kullanılıyor.
- Kesitsel veri.
