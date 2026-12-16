# Ön kayıt: Düşük uçtaki desen artefakt mı?

Yazılma: 11.12.2026. Aşağıdaki kontrollerin hiçbiri çalıştırılmadan, oturum/açlık dosyaları indirilmeden önce. Bu dosya sonradan değiştirilmez.

## Soru

C vitamini çok düşükken (< 0,4 mg/dL) ürik asitle görülen pozitif eğim (birleşik +0,87, %95 GA +0,41 / +1,32) dört biyolojik açıklamaya karşı ayakta kaldı. Biyolojiye geçmeden önce bu eğimin bir ölçüm ya da analiz artefaktı olup olmadığı sınanıyor.

## Veri ve temel model

Üç NHANES döngüsü birlikte (2003-2004, 2005-2006, 2017-2018), deneme 1'in dışlama ölçütleri ve parçalı modeli (kırılma noktaları 0,4 ve 1,2 mg/dL). Ölçülen büyüklük: düşük bölge eğimi.

## Kontroller

**K1, uç değerler**
- K1a: C vitamini < 0,1 mg/dL olanlar çıkarılır (skorbüt düzeyi, en uç grup).
- K1b: ürik asidin ağırlıklı dağılımında en alttaki ve en üstteki %1 çıkarılır.

**K2, model şekli**
- K2a: düşük kırılma noktası 0,4 yerine 0,3 alınır.
- K2b: düşük kırılma noktası 0,4 yerine 0,5 alınır.
- K2c: parçalı model yerine kısıtlı kübik spline kullanılır (5 düğüm, C vitamininin ağırlıksız 5., 27,5., 50., 72,5. ve 95. yüzdeliklerinde). Ölçü: C vitamini 0,1 mg/dL'deki tahmini ürik asit eksi 0,4 mg/dL'deki tahmini ürik asit. Desen gerçekse bu fark negatiftir.

**K3, örnek işleme, yer ve zaman**
- K3a: tabaka × PSU sabit etkileri modele eklenir. NHANES'te her PSU belli bir yerde ve belli bir dönemde ölçülür, bu yüzden yer, dönem ve örnek işleme partisi farkları bu terimlerle emilir.
- K3b: muayene oturumu (sabah / öğleden sonra / akşam) ve açlık süresi (saat) modele eklenir. Kaynak FASTQX dosyaları.

**K4, kas kütlesi ve böbrek ölçüsü**
- K4a: eGFR yerine serum kreatinin (logaritma) ve kol çevresi (kas kütlesinin vekili, BMXARMC) modele girer.
- K4b: eGFR > 120 olanlar çıkarılır. Kreatinin düşüklüğü yüzünden böbrek fonksiyonu yapay olarak yüksek görünen kişiler bu grupta toplanır.

## Karar ölçütleri

Her kontrol için:
- **Dayanıklı:** düşük bölge eğimi pozitif ve %95 güven aralığı sıfırın üstünde. K2c'de fark negatif ve güven aralığı sıfırın altında.
- **Zayıflattı:** eğim pozitif kalıyor ama güven aralığı sıfırı içeriyor, ve nokta tahmini temel modele göre en fazla %50 küçülüyor.
- **Yok etti:** güven aralığı sıfırı içeriyor ve nokta tahmini %50'den fazla küçülüyor (K2c'de fark sıfıra yaklaşıyor ya da pozitif oluyor).

Genel karar:
- Hiçbir kontrol deseni "yok etmediyse": **desen artefakt değil**, biyolojik açıklama aramaya devam edilir (aday H6: böbrek tübülü kaçağı).
- Bir ya da daha fazla kontrol "yok ettiyse": **desen şüpheli**. Hangi kontrolün yok ettiği artefaktın türünü gösterir. Makale adaylığı askıya alınır.

## Ek (karar dışı)

Düzeltilmiş ortalama ürik asidi C vitamini dilimlerine göre gösteren bir şekil çizilir. Dilimler: < 0,1, 0,1-0,2, 0,2-0,3, 0,3-0,4, 0,4-0,6, 0,6-0,8, 0,8-1,0, 1,0-1,2, 1,2-1,4, 1,4-1,7, 1,7-2,0 ve > 2,0 mg/dL.
