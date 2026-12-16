# Keşif sonucu (NHANES 2017-2018) ve tekrar için ek ön kayıt

Yazılma: 11.12.2026. Bu dosya 2003-2006 tekrar verisi analiz edilmeden önce yazıldı.
Ham çıktı: `sonuc_kesif.txt`. Ön kayıt: `HIPOTEZ_onkayit.md` (değiştirilmedi).

## Örneklem

9.254 katılımcıdan 20 yaş üstü, gebe olmayan ve bütün ölçümleri tam olan 3.844 kişi kaldı.
C vitamini dağılımı (ağırlıklı): %18,6'sı 0,4 mg/dL altında, %56,9'u 0,4-1,2 arasında, %24,4'ü 1,2 üstünde.

## Bulgular (C vitamini 1 mg/dL artınca ürik asitteki değişim, mg/dL)

| Model | Eğim | %95 güven aralığı | p |
|---|---|---|---|
| Genel (doğrusal) | +0,013 | -0,115 / +0,141 | 0,83 |
| Düşük bölge (< 0,4) | +0,602 | -0,296 / +1,499 | 0,17 |
| Orta bölge (0,4-1,2) | +0,090 | -0,172 / +0,351 | 0,48 |
| Yüksek bölge (> 1,2) | **-0,239** | -0,391 / -0,088 | **0,004** |
| Fark: yüksek - orta | -0,329 | -0,638 / -0,020 | 0,039 |
| Fark: düşük - orta | +0,512 | -0,601 / +1,625 | 0,34 |

Böbrek fonksiyonu normal olanlarla (eGFR ≥ 60) tekrar edildiğinde tablo aynı kaldı (genel +0,014; bölgeler +0,45 / +0,09 / -0,22).

## Ön kayda göre resmi karar

- Genel eğimin güven aralığı sıfırı içeriyor. Ön kayıttaki ilk kural gereği **resmi sonuç H0: ilişki yok.** H1 ve H2 bu veriyle desteklenmiş sayılmaz.
- **H1 (evrimsel telafi) ayrıca yön olarak da tutmadı.** Düşük bölgede eğimin negatif olması gerekiyordu, pozitif çıktı (anlamlı değil).
- **H2 (böbrek etkisi) şekil ölçütlerini karşıladı** (yüksek bölge negatif ve anlamlı, yüksek-orta farkı anlamlı) ama ilk kural yüzünden desteklenmiş sayılmıyor.

## Ön kayıttaki tasarım hatası

İlk kural (genel doğrusal eğim sıfırdan farklı olmalı) şekil hipotezleriyle çelişiyordu. Etki yalnız en üstteki %24'lük grupta varsa, herkesi kapsayan tek bir doğrusal eğim sıfıra yakın çıkabilir. Bu hata veriye bakmadan önce görülmeliydi. Kural yine de geriye dönük değiştirilmiyor. Doğru yol, keşifte görülen deseni yeni bir hipotez olarak yazıp bağımsız veride sınamak.

Çoklu karşılaştırma notu: keşifte 3 eğim ve 3 fark testi yapıldı. Yüksek bölge eğimi (p = 0,004) 6 test için Bonferroni sınırını (0,0083) geçiyor, yüksek-orta farkı (p = 0,039) geçmiyor.

## Ek ön kayıt: H2' (tekrar verisi 2003-2006 için)

**Hipotez H2':** C vitamini ürik asidi yalnız böbrek eşiğinin üstünde düşürür.

Model, düzeltmeler, kırılma noktaları (0,4 ve 1,2 mg/dL) ve dışlama ölçütleri keşifle birebir aynı. Kod değişmiyor.

Karar ölçütleri:
- **H2' doğrulanır:** yüksek bölge eğimi negatif ve %95 güven aralığı sıfırı içermiyor, VE yüksek-orta farkı negatif ve p < 0,05.
- **Yön tutarlı, kanıt zayıf:** yüksek bölge eğimi negatif ama güven aralığı sıfırı içeriyor.
- **H2' çürür:** yüksek bölge eğimi sıfır ya da pozitif. Keşifteki sinyal büyük olasılıkla şanstı.
- **H1 için ek kontrol:** düşük bölge eğimi tekrar verisinde de negatif ve anlamlı çıkmazsa H1 kesin olarak bırakılır.
