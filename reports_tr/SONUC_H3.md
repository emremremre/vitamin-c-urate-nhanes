# H3 sonucu: C vitamininin kaynağı ve ürik asit

Yazılma: 11.12.2026. Ön kayıt: `HIPOTEZ_H3_onkayit.md`. Literatür: `LITERATUR.md`. Ham çıktı: `sonuc_h3.txt`. Kod: `kod/analiz_h3.py`.

Örneklem: üç NHANES döngüsünden (2003-2004, 2005-2006, 2017-2018) 11.306 yetişkin.

Kod düzeltmesi (karar etkisi yok): ilk çalıştırmada ikincil takviye tanımında, takviye kullanmayanların boş gelen C vitamini değerleri yanlışlıkla dışarıda kaldı. Ön kayıttaki tanım değiştirilmeden yalnız bu hata düzeltildi ve analiz yeniden çalıştırıldı. Ana sonuçlar iki çalıştırmada da aynı.

## Meyve tarafı: ÇÜRÜDÜ

| | Birleşik | 2017-18 | 2003-06 |
|---|---|---|---|
| Düşük bölge eğimi, M0 (diyet düzeltmesi yok) | +0,87 | +0,60 | +1,03 |
| Düşük bölge eğimi, M1 (şeker + enerji + protein) | +0,88 | +0,66 | +1,04 |
| Küçülme | **%-1** | %-9 | %-1 |

- **P1 tuttu:** düşük bölgede C vitamini yüksek olanlar gerçekten daha fazla meyve ve meyve suyu tüketiyor (+12,5 g/gün şeker, p = 0,016). Yani "C vitamini meyveyle geliyor" kısmı doğru.
- **P2 tutmadı:** diyet düzeltmesi düşük bölge eğimini hiç küçültmedi, biraz büyüttü. Küçülme %25'in altında olduğu için ön kayda göre **H3'ün meyve tarafı çürüdü.**
- **P3 tutmadı:** meyve ve meyve suyu şekeri ürik asitle ilişkisiz (10 g/gün başına +0,003, güven aralığı -0,011 / +0,017). Meyve suyu ve bütün meyve ayrı bakıldığında da ilişki yok (keşif analizi).

Literatürle uyumlu: kontrollü deneylerde %100 meyve suyu ürik asidi yükseltmiyor, hatta düşürüyor. NHANES'te daha önce de tahmini fruktozla ilişki bulunmamış.

## Takviye tarafı: DESTEKLENDİ

**P0 tuttu.** Takviye kullananların payı C vitamini arttıkça artıyor:

| Bölge | Takviye kullananların payı |
|---|---|
| Düşük (< 0,4) | %26 |
| Orta (0,4-1,2) | %54 |
| Yüksek (> 1,2) | %79 |

**P4 tuttu.** Yüksek bölgede, C vitamini 1 mg/dL artınca ürik asitteki değişim:

| Grup | Eğim | %95 güven aralığı |
|---|---|---|
| Takviye kullananlar | **-0,31** | -0,42 / -0,19 |
| Takviye kullanmayanlar (n = 732) | +0,11 | -0,10 / +0,33 |
| Fark (etkileşim) | -0,42 | p = 0,0018 |

- İkincil tanım (yalnız 2017-2018, takviyeden C vitamini > 0): aynı yön ve daha güçlü (fark -0,77, p = 0,038). Ancak bu bölgede takviyeden C vitamini almayan yalnız 176 kişi var. Bu sayı ön kayıttaki 200 sınırının altında, bu yüzden ön kayda göre sonuç "yetersiz güç".

Yorum: Yüksek bölgedeki ürik asit düşüşü, kandaki C vitamininin takviyeyle yükseldiği kişilerde görülüyor. Yalnız diyetle yüksek düzeye çıkanlarda görülmüyor. Bu, deneylerdeki doz eşiğiyle uyumlu: günde 500 mg ve üstünde etki var, altında yok. Literatürdeki bir NHANES çalışması (2011-2016) takviyeden **alınan** C vitamini miktarıyla ilişki bulmamıştı. Biz takviye kullananlarda **kandaki** düzeye baktık, bu fark sonuçtaki ayrımı açıklayabilir.

Sınır: Takviye kullananlar başka açılardan da farklı (daha sağlık bilinçli olabilirler). Takviye kullananlar içinde kandaki düzey arttıkça ürik asidin düşmesi bu karışıklığı azaltır ama tamamen dışlamaz.

## Açıklanamayan: düşük bölgedeki pozitif eğim

Ters U şeklinin düşük ucu (C vitamini çok düşükken ürik asidin de düşük olması) üç döngüde de duruyor (birleşik +0,87, p = 0,0004). Diyet bunu açıklamadı.

Sıradaki aday açıklama (H4, sınanmadı): **kontrolsüz şeker hastalığı.** Bilinen iki bulgu birleşince bu deseni üretebilir:
- Kan şekeri çok yüksek olunca idrara şeker kaçar ve bu, ürik asidin idrarla atılımını artırır. Bu yüzden kötü kontrollü diyabette ürik asit düşüktür. NHANES'te HbA1c ile ürik asit arasında ters U ilişkisi daha önce bildirilmiş.
- Yüksek kan şekeri kandaki C vitaminini de düşürür. Diyabetlilerde plazma C vitamini daha düşüktür.

Sonuç: kontrolsüz diyabetliler hem düşük C vitamini hem düşük ürik asit grubunda toplanır ve düşük bölgede pozitif eğim görünür. Sınama: HbA1c (NHANES'te ölçülü) düzeltmeye eklenir ya da HbA1c ≥ 6,5 olanlar çıkarılır. Öngörü: düşük bölge eğimi belirgin şekilde küçülür. Ön kaydı analizden önce yazılmalı.

## Yan not (karar dışı)

M1'de enerji alımı ürik asitle ters ilişkili çıktı (100 kcal başına -0,02). Beklenen yönün tersi. En olası sebep tek günlük kayıtta kilolu kişilerin daha az bildirme eğilimi. Üzerinde durulmadı.
