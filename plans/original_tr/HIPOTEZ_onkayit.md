# Ön kayıt: C vitamini ve ürik asit (NHANES)

Yazılma: 11.12.2026, NHANES verisi indirilmeden ve hiçbir sonuca bakılmadan önce.
Bu dosya analizden sonra değiştirilmeyecek. Sonradan eklenen her şey ayrı bir dosyaya yazılır.

## Arka plan (sohbetten)

İnsanın atalarında iki eski gen kaybı var:
- GULO geni ~60 milyon yıl önce bozuldu, C vitamini üretemiyoruz.
- Ürikaz geni ~15-20 milyon yıl önce büyük maymun atalarımızda kapandı, kanda ürik asit yüksek ve gut riski var.

Eski bir görüş (Proctor 1970, Ames 1981): ürik asit, kaybedilen C vitamininin yerine kanın antioksidanı olarak yükselmiş olabilir.

Önceden bildiğimi açıkça yazıyorum: Klinik deneylerde C vitamini takviyesinin ürik asidi biraz düşürdüğü biliniyor. Yani "ters ilişki var mı" sorusu yeni değil. Bu denemenin yeni kısmı ilişkinin **şekli**: iki farklı mekanizma iki farklı şekil öngörüyor.

## Hipotezler

**H0 (ilişki yok):** Düzeltilmiş analizde serum C vitamini ile serum ürik asit arasında anlamlı bir ilişki yok.

**H1 (evrimsel telafi):** Vücut C vitamini düşükken ürik asidi yüksek tutuyor. Öngörü: ters ilişki **düşük C vitamini bölgesinde** (< 0,4 mg/dL, yani eksiklik ve sınırda eksiklik) yoğunlaşır, yeterli düzeyin üstünde düzleşir.

**H2 (böbrek etkisi):** C vitamini böbrekte ürik asidin geri emilimiyle yarışıyor ve atılımını artırıyor. Bu, C vitamini böbrek eşiğini aşıp idrara geçtiğinde belirginleşir. Öngörü: ters ilişki **yüksek C vitamini bölgesinde** (> 1,2 mg/dL, yaklaşık böbrek eşiği) en dik olur.

## Veri

- Keşif: NHANES 2017-2018.
- Tekrar: NHANES 2003-2004 + 2005-2006 birlikte. Keşif sonucu buradaki veriye bakılmadan yazılır.
- Dahil: 20 yaş ve üstü, gebe olmayan, ürik asit ve C vitamini ölçülmüş, tüm düzeltme değişkenleri eksiksiz.

## Değişkenler

- Sonuç: serum ürik asit (mg/dL).
- Maruziyet: serum C vitamini (mg/dL).
- Düzeltmeler: yaş, cinsiyet, etnik köken, gelir/yoksulluk oranı, vücut kitle indeksi, böbrek fonksiyonu (eGFR, CKD-EPI 2021, ırk terimsiz), serum kotinin (log, sigara ölçüsü), alkol (gram/gün, 1. gün diyet kaydı).

## Analiz

1. Ağırlıklı doğrusal regresyon (MEC ağırlıkları), hata payları tabaka-PSU kümelerine göre sağlam (cluster-robust).
2. Genel model: ürik asit ~ C vitamini + düzeltmeler.
3. Şekil modeli: C vitamini için 0,4 ve 1,2 mg/dL kırılma noktalı parçalı doğrusal model. Üç bölgenin eğimi ayrı ayrı raporlanır:
   - Düşük bölge (< 0,4)
   - Orta bölge (0,4-1,2)
   - Yüksek bölge (> 1,2)
4. Duyarlılık: eGFR < 60 olanlar çıkarılarak tekrar.

## Karar ölçütleri (önceden)

- Genel eğimin %95 güven aralığı sıfırı içeriyorsa: **H0 kabul**, H1 ve H2 desteklenmez.
- **H1 desteklenir:** düşük bölge eğimi negatif ve güven aralığı sıfırı içermiyor, VE düşük bölge eğimi orta ve yüksek bölge eğimlerinden belirgin şekilde daha dik (fark testi p < 0,05).
- **H2 desteklenir:** yüksek bölge eğimi negatif ve güven aralığı sıfırı içermiyor, VE yüksek bölge eğimi orta bölge eğiminden belirgin şekilde daha dik (fark testi p < 0,05).
- İkisi de tutmazsa: "ilişki var ama şekil iki mekanizmayı ayırt etmiyor".
- **Tekrar şartı:** keşifte desteklenen sonucun yönü 2003-2006'da da aynı çıkmazsa sonuç "tutarsız" sayılır.

## Bilinen sınırlar

- Kesitsel veri: aynı anda ölçülmüş, neden-sonuç kanıtlamaz.
- Ölçülemeyen karıştırıcılar kalır (sağlıklı yaşayanların hem C vitamini yüksek hem ürik asidi düşük olabilir).
- Diüretik ve gut ilaçları bu ilk denemede düzeltilmedi.
- 2003-2006 ile 2017-2018 arasında laboratuvar yöntemi değişmiş olabilir; döngüler bu yüzden ayrı analiz ediliyor.
