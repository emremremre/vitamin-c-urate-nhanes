# Sonuç H6: takviye dozu ve ürik asit

Çalıştırma: 11.12.2026. Ön kayıt: `HIPOTEZ_H6_onkayit.md`. Ön kayıt analizden önce, 22:07'de yazıldı. Dosyanın SHA-256 özeti: `715713847067c0196a0b266e059dc83bc6771a09a9425238c6cfa64e2e8e9f5e`.

Kod: `kod/analiz_h6.py`, `kod/takviye_doz.py`. Ham çıktı: `sonuc_h6.txt`.

## Doz hesabının doğrulanması

2003-2006 için hazır doz değişkeni yok. Doz, ürün düzeyindeki kayıtlardan ve NHANES takviye veritabanından hesaplandı. Aynı hesap 2017-2018'de NCHS'nin resmî değişkeniyle (DSQTVC) karşılaştırıldı: 2.660 kişinin hepsinde fark %2'nin altında. Yöntem doğru çalışıyor.

## Örneklem

| | Keşif 2017-2018 | Tekrar 2003-2006 |
|---|---|---|
| Analiz örneklemi (deneme 1 ölçütleri) | 3.844 | 7.462 |
| Takviyeden C vitamini alan | 1.287 | 2.939 |
| Doz ≤ 100 / 100-500 / > 500 mg/gün | 785 / 338 / 164 | 1.692 / 747 / 500 |
| Doz ile serum C vitamini (Spearman, P0) | 0,31 | 0,32 |

## Ana sonuç (P1)

Tablodaki değerler, takviye dozu iki katına çıkınca ürik asidin mg/dL cinsinden değişimidir. Serum C vitamini düzeyi ve diğer etkenler sabit tutulmuştur.

| | Tahmin | %95 güven aralığı | p | P1 |
|---|---|---|---|---|
| Keşif 2017-2018 | -0,046 | -0,092 / -0,001 | 0,046 | Tuttu (sınırda) |
| Tekrar 2003-2006 | -0,009 | -0,028 / +0,011 | 0,36 | Tutmadı (negatif, ama aralık sıfırı içeriyor) |

**Ön kayıttaki ölçüte göre karar: H6 kısmen desteklendi.**

## Kararın yorumu

Ölçütün harfi "kısmen" diyor. Ama sonucun içeriği bundan daha zayıf:

1. **Tekrar verisi daha güçlü ve etkiyi neredeyse dışlıyor.** Tekrar verisinde kişi sayısı iki katından fazla, standart hata yarıdan küçük (0,0095'e karşı 0,021). Güven aralığının alt ucu -0,028. Keşifteki tahmin (-0,046) bu aralığın dışında kalıyor.
2. **Keşifteki sonuç sınırda.** p = 0,046. İlk bulunan etkinin sonra küçük çıkması, tek bir veri setinde sınırda anlamlı bulunan etkilerde sık görülür.
3. **Doz basamakları (P2) düzenli bir azalma göstermedi.**
   - Keşifte 100-500 mg/gün grubu -0,18 ve > 500 mg/gün grubu -0,14 çıktı. Yani en yüksek dozda düşüş artmadı.
   - Tekrarda iki grup da sıfıra yakın: +0,001 ve -0,053.
   - Hiçbir karşılaştırmada güven aralığı sıfırı dışlamadı.
4. **Duyarlılık analizleri her veri setinin kendi sonucunu değiştirmedi.**
   - Keşifte -0,044 ile -0,054 arasında kaldı.
   - Tekrarda -0,001 ile -0,011 arasında kaldı.
5. **Ön kayıtta olmayan, bilgi amaçlı bir hesap.** İki tahmin ters varyansla birleştirildiğinde sonuç -0,015 (güven aralığı -0,032 / +0,002, p = 0,08) çıkıyor. İki veri setinin farkı anlamlı değil (p = 0,11). Bu hesap karar ölçütü değil.

**Kısa ifade:** Serum C vitamini düzeyi bilindiğinde, takviye dozunun ürik asit hakkında söylediği ek bilgi ya yok ya da çok küçük. Dozun iki katına çıkması başına 0,03 mg/dL'den büyük bir etki, tekrar verisiyle uyuşmuyor.

## SVCT1 modeli için anlamı

- **"Doz tepeleri" kurtarma açıklaması desteklenmedi.** Bu açıklamaya göre takviye, serum düzeyinin gösteremediği bir ek etki yapmalıydı. Güçlü olan tekrar verisinde böyle bir etki yok denecek kadar küçük.
- Bu yüzden H3'teki sonuç hâlâ açıklanamıyor. O sonuç şuydu: yüksek bölgedeki düşüş yalnız takviye kullananlarda görülüyor. Bu, SVCT1 modelinin üst kolu için ikinci karşı kanıt olmaya devam ediyor.
- **Ters U'nun alt kolu (ana bulgu) bu testten etkilenmiyor.** Bu test yalnız üst kolun mekanizmasıyla ilgili.

**Makale için sonuç:** SVCT1, tartışma bölümünde yalnız laboratuvar verisiyle uyumlu bir olasılık olarak anılmalı. Bu testin olumsuz sonucu da birlikte yazılmalı.

## Sınırlar

- Doz, son 30 günün ortalaması. Tek seferde ne kadar alındığı ve hangi saatte alındığı bilinmiyor. Bu ölçüm hatası etkiyi olduğundan küçük gösterir. Yani gerçek bir tepe etkisi bu yöntemle kaçırılmış olabilir.
- Kesitsel veri.
- Doz, ürün etiketine dayanıyor.
