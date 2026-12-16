# Ön kayıt H6: takviye dozu ve ürik asit (SVCT1 ortak taşıyıcı modeli)

Yazılma: 11.12.2026, ürik asit ile takviye dozu arasındaki ilişkiye bakılmadan önce. Bu dosya sonradan değiştirilmez.

## Neden bu hipotez

Derin literatür taramasında (`LITERATUR_derin.md`) şu bulundu: böbrekte C vitaminini idrardan geri emen taşıyıcı SVCT1, ürik asidi de taşıyor. C vitamini bu taşımayı yaklaşık 1,67 mg/dL'de yarıya indiriyor (Toyoda ve arkadaşları, 2023, laboratuvar ve fare verisi).

Bu, ters U'nun üst kolunu (C vitamini 1,2 mg/dL'yi geçince ürik asidin düşmesi) açıklayabilir. Ancak H3'te bu düşüş yalnız takviye kullananlarda görüldü. Takviye kullanmayıp C vitamini yüksek olanlarda görülmedi (eğim +0,11). Model yalnız kandaki derişime dayansaydı bu fark olmamalıydı.

## Hipotez H6

Takviye, alındıktan sonraki birkaç saatte kanda ve böbrek tübülünde C vitamini tepeleri yapar. Bu tepelerde tübüldeki C vitamini SVCT1'in ürik asit taşımasını keser ve ürik asit idrarla daha çok atılır. Açlık kanında ölçülen serum C vitamini bu tepeleri göstermez. Tepelerin büyüklüğünü en iyi günlük takviye dozu yansıtır.

**Öngörü:** Takviye kullananlarda, serum C vitamini düzeyi sabit tutulduğunda, günlük takviye dozu arttıkça ürik asit düşer.

**Rakip açıklama (saf derişim modeli):** Etkinin tamamı kandaki ortalama C vitamini düzeyinden geçer. Bu durumda serum C vitamini modeldeyken dozun ek bir etkisi olmaz.

Ters U'nun alt kolu için önerilen SVCT1 mekanizması (geri emme kapasitesinin kişiden kişiye değişmesi) bu veriyle sınanamaz. Bunun için gen verisi ya da idrarda ürik asit ve C vitamini ölçümü gerekir. NHANES'te bunlar yok.

## Veri

- **Keşif:** NHANES 2017-2018.
- **Tekrar:** NHANES 2003-2004 + 2005-2006 (ağırlıklar 2'ye bölünür, döngü sabit terimi modelde).
- Dışlama ölçütleri deneme 1 ile aynı (`kod/analiz.py`, `hazirla`). Ek olarak:
  - yalnız son 30 günde takviyeden C vitamini alanlar (doz > 0),
  - dozu hesaplanamayanlar dışarıda.

## Doz değişkeni

Takviyeden günlük C vitamini dozu (mg/gün, son 30 günün ortalaması). İki veri setinde de aynı yöntemle, ürün düzeyindeki kayıtlardan hesaplanır (`kod/takviye_doz.py`):

    doz = toplam_ürünler[ (kullanılan gün / 30) x (günde alınan miktar / porsiyon miktarı) x porsiyon başına C vitamini ]

- Ürün içerikleri NHANES takviye veritabanından gelir (DSPI, DSII).
- **Yöntem doğrulaması (ön kayıttan önce yapıldı, ürik asit kullanılmadı):** 2017-2018'de bu hesap, NCHS'nin resmî değişkeni DSQTVC'yi 2.660 kişinin hepsinde %2'den küçük farkla verdi.
- NCHS'nin resmî değişkeni doğrudan kullanılmıyor. Sebebi: C vitamini içermeyen takviye kullananları 0 değil "boş" kodluyor.
- Bir kişinin C vitamini içeren ürünlerinden birinde gün, miktar ya da birim çözülemezse, o kişinin dozu eksik sayılır.

## Ön kayıttan önce görülenler (ürik asit içermiyor)

- **Örneklem:**
  - 2017-2018'de analiz örnekleminde 1.287 kullanıcı (104 kişinin dozu eksik).
  - 2003-2006'da 2.939 kullanıcı (157 kişinin dozu eksik).
- **Doz dağılımı:**
  - 2017-2018'de ortanca 60 mg/gün; %25'lik dilim 40, %75'lik dilim 206, %90'lık dilim 560 mg/gün.
  - 2003-2006'da ortanca 75 mg/gün, %90'lık dilim 655 mg/gün.
- **Doz ve serum C vitamini:** kullananlarda Spearman sıra korelasyonu 0,32 (2017-2018) ve 0,32 (2003-2006).
- **Dikkat:** Aynı veri setleri H1-H5'te kullanıldı. Takviye kullananlarda yüksek bölgede (> 1,2) serum C vitamini eğiminin negatif olduğu H3'ten biliniyor. Doz ile ürik asit arasındaki ilişkiye ise hiç bakılmadı.

## Model

**Ana model:** ürik asit = log2(doz) + serum C vitamini (parçalı doğrusal, kırılma 0,4 ve 1,2 mg/dL) + deneme 1'in düzeltmeleri.

- Deneme 1'in düzeltmeleri: yaş, cinsiyet, etnik köken, gelir oranı, BMI, eGFR, log kotinin, alkol.
- Anket ağırlıklı, tasarıma göre varyans (deneme 1'deki kodla aynı).

**Ana istatistik:** log2(doz) katsayısı β. Bu, takviye dozu iki katına çıkınca ürik asidin kaç mg/dL değiştiğini gösterir.

## Öngörüler

- **P0 (ön şart, betimsel):** Doz, serum C vitamini ile pozitif ilişkilidir. Önceden görüldü (r = 0,32).
- **P1 (ana öngörü):** β < 0, ve %95 güven aralığı sıfırı içermez.
- **P2 (doz basamakları, ikincil):** Doz kategorileri ≤ 100, 100-500 ve > 500 mg/gün. Ürik asit kategoriden kategoriye düşer, ve > 500 ile ≤ 100 arasındaki fark negatiftir.

## Karar ölçütleri

- **H6 desteklenir:** P1 hem keşif hem tekrar verisinde tutar.
- **Kısmen desteklenir:** P1 bir veri setinde tutar, diğerinde β negatif ama güven aralığı sıfırı içerir.
- **Çürür:** β iki veri setinin birinde sıfır ya da pozitif çıkar, ya da iki veri setinde de güven aralığı sıfırı içerir.

## Duyarlılık analizleri (karar ölçütü değil, raporlanır)

- **S1:** Ana model + toplam takviye sayısı (DSDCOUNT) + besinden C vitamini (DR1TVC). Amaç, "çok takviye kullanan, sağlığına dikkat eden kişi" karıştırıcılığını azaltmak.
- **S2:** eGFR ≥ 60 olanlarla sınırlı.
- **S3:** Serum C vitamini için parçalı doğrusal yerine 5 düğümlü kısıtlı kübik spline (düğümler kullananların dağılımının %5, 27,5, 50, 72,5 ve 95'lik dilimlerinde).

## Güç

Ürik asidin standart sapmasını 1,2-1,4 mg/dL ve tasarım etkisini 1,5-2 kabul eden kaba bir hesapla, %80 güçle saptanabilecek en küçük etki:
- keşif verisinde yaklaşık iki katına çıkış başına -0,08 mg/dL,
- tekrar verisinde yaklaşık -0,05 mg/dL.

Klinik deneylerde 500 mg/gün C vitamini ürik asidi yaklaşık 0,35 mg/dL düşürüyor. Bu, ortalama multivitamin dozundan (60-75 mg) itibaren yaklaşık 3 kez iki katına çıkmak demek. Bu etkinin bir kısmı serum düzeyi üzerinden geçeceği ve modelde serum düzeyi sabit tutulduğu için, beklenen β küçük olabilir. Keşif verisinde güç sınırlı. Tekrar verisi daha güçlü.

## Bilinen sınırlar

- Kesitsel veri. Yüksek doz kullananlar başka açılardan da farklı olabilir. S1 bunu yalnız kısmen azaltır.
- Doz 30 günün ortalaması. Dozun günün hangi saatinde ve kaç parça halinde alındığı bilinmiyor.
- Doz tahmini ürün etiketine dayanıyor. Etiket miktarı gerçek içerikten farklı olabilir.
