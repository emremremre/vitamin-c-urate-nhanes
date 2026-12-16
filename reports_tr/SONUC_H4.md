# H4 sonucu: Kan şekeri, düşük uçtaki pozitif eğimi açıklıyor mu?

Yazılma: 11.12.2026. Ön kayıt: `HIPOTEZ_H4_onkayit.md`. Ham çıktı: `sonuc_h4.txt`. Kod: `kod/analiz_h4.py`.
Örneklem: üç döngüden HbA1c ölçülmüş 11.284 yetişkin.

## Karar: H4 ÇÜRÜDÜ

| | Birleşik | 2017-18 | 2003-06 |
|---|---|---|---|
| Düşük bölge eğimi, M0 | +0,87 | +0,62 | +1,03 |
| M2a (HbA1c düzeltmesi), küçülme | %-1 | %2 | %-1 |
| M2b (HbA1c ≥ 6,5 çıkarıldı), küçülme | %-2 | %0 | %-2 |

Küçülme her iki modelde de %25'in altında. Ön kayda göre H4 çürüdü.

## Ön şartlar

- **Q1 zayıf tuttu.** HbA1c ≥ 6,5 olanların payı düşük C vitamini bölgesinde %9,4, orta bölgede %8,1. Fark var ama eğimi açıklayacak kadar büyük değil. Önsel beklentideki çekince doğru çıktı.
- **Q2 tutmadı (yazıldığı haliyle).** HbA1c 8'in üstünde ürik asitle ilişki anlamsız (-0,04). Buna karşılık 6,5-8 arasında ürik asit belirgin şekilde düşüyor (-0,57, p < 0,0001). Yani kan şekeri ürik asidi gerçekten düşürüyor, ama bu düşüş öngördüğüm eşikten (8) daha erken başlıyor. Mekanizma veride var, yalnız düşük C vitamini ucunu açıklamıyor.

## Ara durum

Düşük C vitamini ucundaki pozitif eğim şunlardan sonra hâlâ yerinde duruyor:
- yaş, cinsiyet, etnik köken, gelir, kilo, böbrek fonksiyonu, sigara (kotinin), alkol,
- diyet: meyve şekeri, toplam şeker, enerji, protein,
- kan şekeri: HbA1c düzeltmesi ve diyabetlileri çıkarma.

Desen 15 yıl arayla iki ayrı veri setinde görülüyor. Bu aşamada bilinen bir karıştırıcıyla açıklanamayan, sağlam bir desen.

## Sıradaki aday: H5, "yedek antioksidan tüketimi" (sınanmadı)

H1'in tersi bir fikir. H1, C vitamini düşükken vücudun ürik asidi **yükselttiğini** öne sürüyordu. Bu iki veri setinde de çürüdü. H5 ise şunu söylüyor: C vitamini tükenince sıra ürik aside gelir ve ürik asit **tüketilir**.

Dayanak (hatırladığım kadarıyla, kaynağı kontrol edilmeli): Frei ve arkadaşlarının 1988 tarihli laboratuvar deneylerinde kan plazması oksidan strese maruz bırakıldığında önce C vitamini tükeniyor, ardından ürik asit ve diğer antioksidanlar tüketilmeye başlıyor.

Öngörü: Oksidan yükü yüksek olanlarda C vitamini çok düşük düzeye iner ve ürik asit de tüketilmeye başlar. Pozitif eğim yalnız en düşük uçta görülür. Bu tam olarak gözlenen şekil.

Sınanabilir öngörüler (ön kayıtla yazılacak):
- Düşük uçtaki pozitif eğim sigara içenlerde (yüksek kotinin) içmeyenlerden belirgin şekilde daha güçlüdür. Kotinin şimdiye kadar yalnız düzeltme değişkeniydi, etkileşimi sınanmadı.
- Aynı şey iltihap belirteci CRP yüksek olanlarda da görülür (NHANES'te ölçülü).
- Orta ve yüksek C vitamini bölgelerinde bu etkileşim görülmez.

Bu doğrulanırsa, bulgu ilk sohbetteki evrimsel soruya ters yönden bağlanır: ürik asit C vitamininin yerine geçen bir antioksidan olarak gerçekten iş görüyor olabilir, ama düzeyi yükselerek değil, yedek olarak harcanarak.
