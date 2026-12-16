# Derin literatür taraması protokolü

Yazılma: 11.12.2026, aramalar çalıştırılmadan önce.

## Amaç

Bulgularımızın daha önce yayımlanıp yayımlanmadığını belirlemek:
- **B1:** Yüksek serum C vitamininde düşük ürik asit (önceki taramada zaten yayımlanmış bulundu).
- **B2:** Yüksek bölgedeki düşüşün takviye kullananlarda görülüp kullanmayanlarda görülmemesi.
- **B3:** Çok düşük serum C vitamininde ürik asitle pozitif ilişki, yani ters U ya da eşik biçimli ilişki. Asıl soru bu.
- **B4:** B3'ü açıklayabilecek bir mekanizma önerisi ya da bulgusu (özellikle böbrek tübülü, ortak taşıyıcılar).

## Kaynaklar

- **PubMed** (NCBI E-utilities): başlık ve özet araması.
- **Europe PMC** (REST API): açık erişimli makalelerin **tam metninde** arama. Şekil bulguları çoğu zaman özette değil, sonuçlar bölümünde ya da ek materyalde geçer.

## Aramalar

PubMed:
- **P1, ana küme:** (ascorbic acid OR ascorbate OR vitamin C) AND (uric acid OR urate OR hyperuricemia) AND (serum OR plasma OR blood), başlık/özette, yalnız insan çalışmaları.
- **P2, şekil:** P1 AND (nonlinear OR non-linear OR U-shaped OR inverted OR J-shaped OR threshold OR spline OR dose-response OR curvilinear).
- **P3, böbrek mekanizması:** (ascorbate OR vitamin C) AND (urate OR uric acid) AND (tubular OR renal leak OR SLC23A1 OR SVCT1 OR URAT1 OR SLC22A12 OR SLC2A9 OR GLUT9 OR fractional excretion).
- **P4, Mendel randomizasyonu:** (vitamin C OR ascorbate) AND (urate OR uric acid OR gout) AND Mendelian randomization.

Europe PMC (tam metin):
- **E1:** (vitamin C OR ascorbic OR ascorbate) AND (uric acid OR urate) AND (inverted U OR inverted-U OR U-shaped OR nonlinear OR non-linear OR J-shaped OR threshold OR spline).

## Eleme ölçütleri

Bir çalışma **aday** sayılır, eğer:
- insanlarda kanda C vitamini (serum/plazma) ya da C vitamini alımı ile kandaki ürik asit arasındaki ilişkiyi ölçüyorsa, ve
- ilişkinin şeklini (doğrusal olmayan model, dilim ya da çeyreklik analizi), takviye ayrımını ya da böbrek mekanizmasını ele alıyorsa.

Elenir: hayvan ve hücre çalışmaları (mekanizma için ayrıca not edilir), yalnız gut tedavisi ilaç deneyleri, C vitamini ve ürik asidin yalnız ayrı ayrı başka sonuçlarla ilişkilendirildiği çalışmalar.

## Yenilik kararı

Her bulgu (B1-B4) için:
- **Yayımlanmış:** aynı bulgu en az bir çalışmada açıkça raporlanmış.
- **Kısmen:** benzer bir bulgu var ama farklı ölçümle (örneğin alım yerine kan düzeyi) ya da farklı nüfusta.
- **Bulunamadı:** bu taramada rastlanmadı. Bu, yeni olduğunun kanıtı sayılmaz. Taramanın sınırları ayrıca yazılır.
