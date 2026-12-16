# Artefakt kontrolü sonucu

Yazılma: 11.12.2026. Ön kayıt: `ARTEFAKT_onkayit.md`. Ham çıktı: `sonuc_artefakt.txt`. Kod: `kod/analiz_artefakt.py`. Şekil: `sekil/ters_u.png` (veri `sekil/dilimler.csv`, çizim `kod/sekil_ciz.py`).

## Karar: DESEN ARTEFAKT DEĞİL

Dokuz kontrolün dokuzu da ön kayıttaki "dayanıklı" ölçütünü geçti.

| Kontrol | Düşük bölge eğimi | %95 GA | Sonuç |
|---|---|---|---|
| Temel model | +0,87 | +0,41 / +1,32 | |
| K1a: C vitamini < 0,1 çıkarıldı | +1,04 | +0,53 / +1,55 | Dayanıklı |
| K1b: ürik asidin uç %1'leri çıkarıldı | +0,79 | +0,34 / +1,23 | Dayanıklı |
| K2a: kırılma noktası 0,3 | +1,26 | +0,49 / +2,03 | Dayanıklı |
| K2b: kırılma noktası 0,5 | +0,66 | +0,33 / +0,99 | Dayanıklı |
| K2c: esnek eğri, ürik(0,1) - ürik(0,4) | -0,14 | -0,25 / -0,03 | Dayanıklı |
| K3a: yer/dönem sabit etkisi (90 PSU) | +0,80 | +0,33 / +1,27 | Dayanıklı |
| K3b: muayene oturumu + açlık süresi | +0,87 | +0,42 / +1,33 | Dayanıklı |
| K4a: eGFR yerine kreatinin + kol çevresi | +0,84 | +0,39 / +1,30 | Dayanıklı |
| K4b: eGFR > 120 çıkarıldı | +0,79 | +0,27 / +1,32 | Dayanıklı |

Yorum:
- Desen birkaç uç değerden gelmiyor. Skorbüt düzeyindekiler çıkarılınca güçleniyor bile.
- Seçilen kırılma noktasına bağlı değil. Esnek bir eğri de aynı şekli veriyor.
- Muayene yeri, dönemi ve örnek işleme partisi farklarından gelmiyor. Sabah/akşam oturumu ve açlık süresi de etkilemiyor.
- Kas kütlesi ve böbrek fonksiyonunun ölçülme biçimi de açıklamıyor.

## Şekil ne gösteriyor

C vitamini dilimlerine göre düzeltilmiş ürik asit farkı (referans dilim 0,4-0,6 mg/dL):
- Ürik asit C vitamininin en düşük dilimlerinden (~0,15 mg/dL) ~0,7 mg/dL'ye kadar yaklaşık 0,25 mg/dL yükseliyor. Tepe noktası ~0,6-0,8 mg/dL dilimi.
- 1,2 mg/dL'nin üstünde düşüyor. En üst dilimde (> 2,0) referansa göre 0,44 mg/dL düşük.

**Etkinin büyüklüğü konusunda dürüstlük:** Düşük uçtaki yükseliş küçük (~0,25 mg/dL). Gut eşiği 6,8 mg/dL ve ortalama ürik asit 5,4 mg/dL. Klinik önemi büyük olmayabilir. Düşük uçtaki tek tek dilimlerin güven aralıkları sıfırı içeriyor. İstatistiksel olarak sağlam olan, dilimlerin birlikte oluşturduğu eğilim. İlginç olan büyüklük değil, şeklin dört biyolojik açıklamaya ve dokuz artefakt kontrolüne dayanması.

## Bu aşamada bulunan bir kod hatası

Kontroller sırasında, NHANES dosyalarını okuyan kütüphanenin 0 değerlerini 0 yerine 5,4×10⁻⁷⁹ gibi çok küçük bir sayı olarak getirdiği görüldü. K3b'de sabah oturumu (kod 0) bu yüzden dışarıda kaldı ve model bozuldu (ilk çalıştırmada eğim -172 çıktı, açıkça hatalı). Okuma fonksiyonu düzeltildi. Bütün analizler (deneme 1-4) yeniden çalıştırıldı ve eski çıktılarla karşılaştırıldı: yalnız bir ara sayı değişti ("muayene ağırlığı > 0" satırı; ağırlığı 0 olanların zaten laboratuvar ölçümü yok). Hiçbir tahmin ve hiçbir karar değişmedi. Eski çıktılar `sonuc_eski_0hatasi/` klasöründe.

## Sırada

Desen gerçek ve bilinen açıklamalarla açıklanamıyor. İki yol var:
1. **Biyoloji:** aday H6, böbrek tübülü kaçağı. NHANES'te idrar albümin/kreatinin oranı var, ama idrarda C vitamini ve ürik asit ölçülmüyor. Bu yüzden sınama dolaylı olacak.
2. **Yayın hazırlığı:** derin literatür taraması (PubMed, tam metinler), sonra kısa bir araştırma notu taslağı. Bulgu şu haliyle "açıklanamayan ama sağlam bir desen ve elenen dört açıklama" olarak yazılabilir. `YAYIN.md`'deki eşikten eksik kalan: derin tarama ve bir uzmanın okuması.
