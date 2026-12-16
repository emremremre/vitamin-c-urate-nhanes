# Ön kayıt H5: Yedek antioksidan tüketimi

Yazılma: 11.12.2026. CRP dosyaları indirilmeden, sigara/CRP etkileşimine ve bilirubine hiç bakılmadan önce. Bu dosya sonradan değiştirilmez.
Emre'nin kararı: herkese açık değil, yerel ön kayıt.

## Neden bu hipotez

C vitamini çok düşükken (< 0,4 mg/dL) ürik asitle görülen pozitif eğim diyet (H3) ve kan şekeri (H4) düzeltmelerinden sonra da duruyor (birleşik +0,87).

## Dayanak (doğrulandı)

Frei, Stocker ve Ames (PNAS 1988, 85:9748-9752): Kan plazması sabit hızla oksidan radikallere maruz bırakılınca önce C vitamini (askorbat) ve tiyol grupları tükeniyor. Ardından sırayla **bilirubin, ürik asit** ve E vitamini tüketiliyor. Aktive edilmiş beyaz kan hücreleri plazmada önce C vitaminini hızla oksitliyor, ardından ürik asidin bir kısmını tüketiyor.

## Hipotez H5

Oksidan yükü yüksek olan kişilerde C vitamini çok düşük düzeylere iner. C vitamini tükenince yedek antioksidanlar (bilirubin, ürik asit) tüketilmeye başlar. Bu yüzden C vitamininin en düşük ucunda ürik asit de düşük çıkar ve pozitif eğim görülür. Orta ve yüksek C vitamini bölgelerinde C vitamini tükenmediği için bu etki görülmez.

## Veri

- NHANES 2003-2004, 2005-2006, 2017-2018 birlikte, deneme 1'deki dışlama ölçütleriyle. Ayrıca iki küme (2017-18 ve 2003-06) ayrı raporlanır.
- **Sigara içen:** serum kotinin ≥ 10 ng/mL.
- **CRP:** L11_C ve CRP_D (LBXCRP, mg/dL, 10 ile çarpılarak mg/L'ye çevrilir), HSCRP_J (LBXHSCRP, mg/L). **Yüksek CRP:** ≥ 3 mg/L. CRP analizinde CRP'si ölçülmüş olanlar kullanılır.
- **Bilirubin:** serum toplam bilirubin (LBXSTB, mg/dL), biyokimya dosyalarından.

## Modeller

- **Etkileşim modeli:** deneme 1'in parçalı modeli (kırılma noktaları 0,4 ve 1,2 mg/dL, aynı düzeltmeler, kotinin logaritması dahil) + grup göstergesi (sigara ya da yüksek CRP) + grup göstergesinin üç C vitamini terimiyle çarpımları. Her bölgenin eğimi iki grupta ayrı ayrı hesaplanır.
- **Bilirubin modeli:** aynı parçalı model, sonuç değişkeni ürik asit yerine bilirubin.

## Öngörüler

- **R0 (betimsel ön şart):** Sigara içenlerin ve yüksek CRP'lilerin payı düşük C vitamini bölgesinde orta bölgeden fazladır.
- **R1 (ana):** Düşük bölgede ürik asit eğimi sigara içenlerde içmeyenlerden daha pozitiftir (etkileşim > 0, p < 0,05).
- **R2 (ana):** Düşük bölgede ürik asit eğimi yüksek CRP'lilerde düşük CRP'lilerden daha pozitiftir (etkileşim > 0, p < 0,05).
- **R3 (özgüllük):** Orta bölgede sigara etkileşimi ve CRP etkileşimi anlamlı değildir (%95 güven aralığı sıfırı içerir).
- **R4 (bağımsız öngörü):** Bilirubin modelinde düşük bölge eğimi pozitiftir (%95 güven aralığı sıfırın üstünde). Çünkü bilirubin, Frei'nin sıralamasında C vitamininden hemen sonra tüketilen antioksidandır.

## Karar ölçütleri

- **H5 desteklenir:** R1 ve R2'den en az biri tutar, R4 tutar, ve etkileşimin yönü iki kümede de aynıdır (nokta tahminleri pozitif).
- **Kısmen desteklenir:** yalnız R4 tutar, ya da yalnız R1 veya R2 tutar.
- **Çürür:** R1, R2 ve R4'ün hiçbiri tutmaz.
- R3 tutmazsa (etkileşim orta bölgede de varsa) etki "tükenme"ye özgü değildir. Destek zayıflamış olarak raporlanır.

## Bilinen sınırlar

- **Güç düşük.** Düşük bölgede ~1.800 kişi var. Etkileşim testleri bu sayıda zayıf kalabilir. Anlamsız bir etkileşim, H5'e karşı güçlü kanıt sayılmaz.
- Sigara ürik asidi başka yollardan da etkileyebilir. Literatürde sigara ile ürik asit arasındaki ilişkinin yönü tutarsız.
- 2003-2006 CRP ölçümü standart, 2017-2018 ölçümü yüksek duyarlıklı yöntemle yapıldı. 3 mg/L eşiği iki yöntemde de ölçülebilir aralıkta.
- Bilirubin karaciğer ve kalıtsal durumlardan (Gilbert sendromu gibi) güçlü şekilde etkilenir. Bu gürültü R4'ü zorlaştırır.
- Kesitsel veri.
