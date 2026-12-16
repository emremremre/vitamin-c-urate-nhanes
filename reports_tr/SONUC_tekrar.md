# Tekrar sonucu (NHANES 2003-2004 + 2005-2006)

Yazılma: 11.12.2026. Ham çıktı: `sonuc_tekrar.txt`. Kod keşiften sonra değişmedi (yalnız çıktı kodlaması UTF-8 yapıldı).

## Örneklem

20.470 katılımcıdan ölçütlere uyan 7.462 kişi. C vitamini dağılımı: %15,9'u 0,4 altında, %56,0'ı 0,4-1,2 arasında, %28,1'i 1,2 üstünde.

## Bulgular, iki veri seti yan yana

| Model | Keşif 2017-18 | Tekrar 2003-06 |
|---|---|---|
| Genel (doğrusal) | +0,01 (anlamsız) | **-0,19** (p < 0,0001) |
| Düşük bölge (< 0,4) | +0,60 (p = 0,17) | **+1,03** (p = 0,0006) |
| Orta bölge (0,4-1,2) | +0,09 (anlamsız) | **-0,32** (p < 0,0001) |
| Yüksek bölge (> 1,2) | **-0,24** (p = 0,004) | **-0,27** (p < 0,0001) |
| Fark: yüksek - orta | -0,33 (p = 0,039) | +0,05 (p = 0,61) |

Birim: C vitamini 1 mg/dL artınca ürik asitteki değişim (mg/dL). Böbrek fonksiyonu normal olanlarla (eGFR ≥ 60) sonuçlar aynı.

## Ön kayda göre karar

- **H1 (evrimsel telafi): kesin olarak bırakıldı.** Düşük bölgede eğimin negatif olması gerekiyordu. İki veri setinde de pozitif çıktı, tekrar verisinde anlamlı olarak.
- **H2' (yalnız böbrek eşiğinin üstünde etki): doğrulanmadı.** Yüksek bölgedeki negatif eğim tekrarladı (-0,24 ve -0,27, ikisi de anlamlı). Ama "yalnız eşiğin üstünde" kısmı tekrarlamadı: 2003-2006'da orta bölge de en az o kadar negatif. Ek ön kayıttaki üç kategori bu durumu kapsamıyordu. İkinci şart (yüksek-orta farkı) tutmadığı için sonuç "doğrulanmadı".
- Orta bölge iki veri setinde tutarsız (+0,09 ve -0,32). Keşifteki güven aralığı tekrar sonucunu dışlıyor. İki tahmin arasındaki fark yaklaşık 3 standart hata, yani şansla açıklanması zor. Olası sebepler: 15 yıl arayla değişen laboratuvar yöntemi, beslenmedeki değişim ya da keşif örnekleminin küçüklüğü.

## İki veri setinde de tutarlı olan

1. **Yüksek C vitamini bölgesinde ürik asit düşüyor.** Etki küçük: 1,2'den 2,0 mg/dL'ye çıkış ~0,2 mg/dL daha düşük ürik asit demek. Klinik deneylerdeki takviye etkisiyle (~0,5 mg/dL) aynı büyüklük düzeyinde.
2. **Çok düşük C vitamini bölgesinde ilişki ters yönde: C vitamini arttıkça ürik asit de artıyor.** Bunu beklemiyordum. İlişkinin şekli ters U: ~0,4 mg/dL'ye kadar çıkıyor, sonra iniyor.

## Ters U için aday açıklama (yeni hipotez H3, henüz sınanmadı)

C vitamininin iki ana kaynağı var ve bunlar farklı "yan yük" taşıyor:
- **Meyve ve meyve suyu:** C vitamini ile birlikte fruktoz da gelir. Fruktoz ürik asidi yükseltir. Yetersizlikten yeterliliğe çıkış çoğunlukla daha fazla meyve ve meyve suyuyla olur.
- **Takviye hapı:** Fruktoz taşımaz. Kandaki C vitamini doyum düzeyini aşanlar büyük ölçüde takviye kullananlar.

Ayrıca çok az yemek yiyenlerde hem C vitamini hem de ürik asidin kaynağı olan pürin alımı düşük olabilir.

H3'ün öngörüsü: diyetteki toplam şeker, enerji ve protein alımı düzeltmeye eklenirse düşük bölgedeki pozitif eğim belirgin şekilde küçülür (yarıdan fazla). Yüksek bölgedeki negatif eğim ise en çok takviye kullananlarda görülür. Bu iki öngörü, sınanmadan önce ayrı bir ön kayıtla yazılmalı.

## Sınırlar

- Kesitsel veri: aynı anda ölçülmüş, neden-sonuç kanıtlamaz.
- Diüretik, gut ilacı ve takviye kullanımı düzeltilmedi.
- Bulguların yayımlanmış literatürde olup olmadığı henüz taranmadı. NHANES'te C vitamini ile ürik asit arasındaki ters ilişki büyük olasılıkla daha önce raporlandı. Ters U şeklinin ve "kaynağa göre yan yük" açıklamasının yeni olup olmadığı bilinmiyor.
