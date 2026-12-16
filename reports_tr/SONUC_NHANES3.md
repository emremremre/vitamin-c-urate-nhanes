# NHANES III doğrulama testi: sonuç

Yazılma: 14.12.2026. Ön kayıt: https://osf.io/r6q28 (herkese açık, 14.12.2026 22:05, Türkiye saati). İlk gerçek çalıştırma: 22:06, kayıttan sonra. Ham çıktı `sonuc_nhanes3_gercek.txt`, kod `kod/analiz_nhanes3.py` (OSF'teki kopyayla aynı), şekil `sekil/ters_u_nhanes3.png`.

## Karar: KISMEN DOĞRULANDI. Asıl yeni bulgu (düşük uçtaki artış) DOĞRULANDI.

| C vitamini bölgesi | 2017-2018 (n = 3.844) | 2003-2006 (n = 7.462) | NHANES III, 1988-1994 (n = 12.920) |
|---|---|---|---|
| 0,4 mg/dL altı | +0,60 (−0,30 / +1,50) | +1,03 (+0,48 / +1,58) | **+0,74 (+0,37 / +1,12), p = 0,0002** |
| 0,4-1,2 | +0,09 (−0,17 / +0,35) | −0,32 (−0,44 / −0,20) | −0,22 (−0,35 / −0,09) |
| 1,2 üstü | −0,24 (−0,39 / −0,09) | −0,27 (−0,38 / −0,16) | **−0,01 (−0,15 / +0,13), p = 0,89** |

Sayılar: C vitamini 1 mg/dL arttığında ürik asitteki değişim (mg/dL), parantezde %95 güven aralığı.

- **Artış (H-rise): doğrulandı.** Ön kayıttaki ölçüt, alt güven sınırının sıfırın üstünde olmasıydı; +0,37 çıktı.
- **Düşüş (H-fall): doğrulanmadı.** 1,2 mg/dL üstünde eğim sıfır. NHANES III'te düşüş daha erken, 0,4 ile 1,2 arasında oluyor; sonrası düz.
- **"Kısmen" kararı hakkında dürüst not:** Kural, ikinci eğimin nokta tahmininin beklenen yönde olmasını istiyordu. −0,01 bu koşulu yalnız işaret olarak sağlıyor; pratikte sıfır. Kararı taşıyan, artış sonucudur.

## Ön kayıtlı ek analizler

| Analiz | 0,4 altı | 1,2 üstü |
|---|---|---|
| S1: böbrek işlevi normal olanlar (eGFR ≥ 60, n = 12.136) | +0,71 (+0,36 / +1,07) | +0,03 (−0,13 / +0,18) |
| S4: takviye kullanmayanlar (n = 8.002) | +0,56 (+0,12 / +1,00) | +0,14 (−0,10 / +0,38) |
| S5: yaş ve BMI esnek | +0,67 (+0,29 / +1,04) | −0,03 (−0,17 / +0,11) |

- **S2 (esnek eğri): yarısı tuttu.** Ürik(0,7) − ürik(0,2) = +0,06 (−0,06 / +0,18); beklenen artış bu ölçüde anlamlı değil. Ürik(1,4) − ürik(0,7) = −0,10 (−0,19 / −0,00), beklenen yönde. Eğrinin tepesi 0,46 mg/dL'de (öngörülen aralık 0,4-1,2). Tepe eski verilerden daha solda olduğu için 0,7 noktası burada zaten inişte kalıyor.
- **S3 (dilimler):** 0,4-0,6 dilimine göre ürik asit, 0,1 altında −0,24 (−0,40 / −0,09), 0,1-0,2'de −0,21 (−0,35 / −0,08), 0,2-0,3'te −0,16 (−0,29 / −0,04). Eski verilerde tek tek dilimler sıfırı içeriyordu; burada en düşük üç dilim içermiyor.

## Denetim

- OSF'ten indirilen iki dosyanın SHA-256 özeti mühürle aynı (f6a22992…, bd7a037e…).
- `denetim_nhanes3/bagimsiz_denetim.py`: projenin hiçbir fonksiyonunu kullanmayan ikinci bir kod; n, üç eğim ve güven aralıkları birebir aynı.
- Aynı betikte NCHS'nin 52 kopya ağırlığıyla varyans (sonradan eklenen denetim): artış +0,74 (+0,41 / +1,07), 1,2 üstü −0,01 (−0,14 / +0,12). Karar değişmiyor.

## Sonradan (ön kayıtta yok)

`denetim_nhanes3/uc_set.py`: üç veri setinde artış birbiriyle uyumlu (heterojenlik p = 0,60; birleşik +0,81, +0,53 / +1,09). 1,2 üstündeki eğim uyumlu değil (p = 0,01).

## Ne anlama geliyor?

- Düşük C vitamininde ürik asidin de düşük olması, yaklaşık 13'er yıl arayla toplanmış üç ayrı örneklemde aynı yönde. Son test, plan herkese açık kaydedildikten sonra yapıldı. Bu, bulgunun rastlantı ya da sonradan seçilmiş bir desen olduğu itirazını büyük ölçüde kapatıyor.
- Neden olduğu hâlâ bilinmiyor. Veri kesitsel; ölçülmemiş bir etken (zayıf beslenme, süregen hastalık) ikisini birden düşürüyor olabilir. Takviye kullanmayanlarda da görülmesi takviyeyi açıklama olmaktan çıkarıyor.
- Etki küçük: en düşük dilimde yaklaşık 0,24 mg/dL, ortalama ürik asit 5,35 mg/dL iken.
- "Ters U" adı bu haliyle fazla iddialı. Üç sette ortak olan, düşük uçtaki artış; inişin nerede başladığı setten sete değişiyor.
- Düşüşün neden kaybolduğu bilinmiyor. Laboratuvar ve dönem farkı ön kayıtta sınırlılık olarak yazılmıştı; o yıllarda takviye kullanımı da daha azdı (%42,5). İkisi de sınanmadı.
- NHANES III aynı anket programından olduğu için bazı dergiler bunu "dış doğrulama" saymıyor (`YAYIN.md`).
