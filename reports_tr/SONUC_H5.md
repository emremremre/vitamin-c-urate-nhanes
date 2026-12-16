# H5 sonucu: Yedek antioksidan tüketimi

Yazılma: 11.12.2026. Ön kayıt: `HIPOTEZ_H5_onkayit.md`. Ham çıktı: `sonuc_h5.txt`. Kod: `kod/analiz_h5.py`.
Örneklem: üç döngüden 11.306 yetişkin (CRP ölçülmüş 11.293).

## Karar: H5 ÇÜRÜDÜ

R1, R2 ve R4'ün hiçbiri tutmadı.

| Öngörü | Birleşik sonuç | 2017-18 | 2003-06 | Durum |
|---|---|---|---|---|
| R0: sigara içen payı düşük bölgede fazla | %51 / %25 / %16 | | | Tuttu |
| R0: yüksek CRP payı düşük bölgede fazla | %46 / %36 / %28 | | | Tuttu |
| R1: sigara içenlerde düşük bölge eğimi daha pozitif | etkileşim **-0,65** (p = 0,17) | -0,04 | -0,94 | **Ters yönde**, tutmadı |
| R2: yüksek CRP'de düşük bölge eğimi daha pozitif | etkileşim +0,28 (p = 0,40) | +0,26 | +0,24 | Yön doğru, anlamsız |
| R4: bilirubinde düşük bölge eğimi pozitif | -0,01 (p = 0,87) | -0,07 | +0,02 | Tutmadı |

## En öğretici sonuç

Düşük uçtaki pozitif eğim sigara **içmeyenlerde** daha güçlü:
- Sigara içmeyenlerde +1,18 (p = 0,001).
- Sigara içenlerde +0,53 (p = 0,09).

CRP'si düşük olanlarda da açıkça var: +0,73 (p = 0,007).

Yani desen oksidan yükü yüksek kişilerin işi değil. Sigara içmeyen ve iltihabı olmayan insanlarda da duruyor. "Yedek antioksidan tüketimi" açıklaması bu veriyle uyuşmuyor. CRP etkileşiminin iki kümede de öngörülen yönde (pozitif) çıkması zayıf bir iz, ama anlamlı değil. Ön kayıtta belirtildiği gibi güç düşük.

## Ara durum: dört açıklama elendi

Düşük C vitamini ucundaki pozitif eğim (birleşik +0,87) şunlara rağmen duruyor:

| Hipotez | Açıklama | Sonuç |
|---|---|---|
| H1 | Vücut C vitamini düşükken ürik asidi yükseltir | Ters yönde, çürüdü |
| H3 | Meyve fruktozu ve diyet | Açıklamadı |
| H4 | Kontrolsüz diyabet | Açıklamadı |
| H5 | Oksidan yükü, yedek antioksidan tüketimi | Açıklamadı, sigara etkisi ters yönde |

## Yan not (karar dışı, önceden öngörülmedi)

Bilirubin orta C vitamini bölgesinde C vitaminiyle pozitif ilişkili (+0,05, p = 0,002, iki kümede de aynı yön). Bunun üzerinde durulmadı.

## Sırada ne olmalı

Dört açıklama elendikten sonra en önemli soru şu: **desen gerçek mi, yoksa bir ölçüm ya da analiz artefaktı mı?** Yeni bir biyolojik hipotezden önce şunlara bakılmalı:
1. Desen birkaç uç değerden mi geliyor? En düşük C vitamini değerleri (< 0,1 mg/dL) çıkarılınca ne oluyor?
2. Kırılma noktalarına bağlı mı? Esnek bir eğriyle (spline) şekil yeniden çizilmeli.
3. Örnek işleme: C vitamini kan örneğinde bekledikçe bozulur. Bozulmanın muayene merkezi ya da dönemle ilişkisi var mı?
4. Kas kütlesi: eGFR kreatininden hesaplanıyor. Kas kütlesi düşük kişilerde böbrek fonksiyonu olduğundan iyi görünür. Bu durum düzeltmeyi bozuyor olabilir.

Bunlar geçilirse aday biyolojik açıklama: **böbrek tübülü kaçağı.** Böbrekte hem C vitamini hem ürik asit aynı bölgede (proksimal tübül) geri emilir. Bu bölgede işlev bozukluğu olanlar ikisini birden idrarla kaybeder ve ikisi de kanda düşük çıkar. eGFR süzme işlevini ölçer, geri emilimi ölçmez. Bu yüzden bu bozukluk şimdiye kadarki düzeltmelerde görünmez kalmış olabilir.
