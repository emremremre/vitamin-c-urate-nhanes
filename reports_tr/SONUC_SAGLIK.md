# Sonuç: düşük uçtaki artış hastalık ya da zayıflıkla açıklanmıyor

14.12.2026. Plan: `SAGLIK_plan.md`, analizden önce mühürlendi (`SAGLIK_plan.sha256`). Gerçek analiz bir kez çalıştırıldı (`sonuc_saglik_gercek.txt`).

## Karar

- **Birincil: KALIYOR.** Hastalık, zayıflık ve beslenme göstergeleri hesaba katılınca artış %3 küçüldü.
- **İkincil: SAĞLIKLILARDA DA VAR.** Hasta, zayıf ya da sağlığı kötü olan herkes çıkarılınca da artış duruyor, ama tahmin daha küçük ve aralık geniş.

## Sayılar

C vitamini 0,4 mg/dL'nin altındayken, 1 mg/dL artışa karşılık ürik asit değişimi (mg/dL, %95 aralık):

| Model | 2003-2006 | 2017-2018 | NHANES III | Birleşik |
|---|---|---|---|---|
| M0, eski model, aynı kişiler (n = 23.161) | +0,97 | +0,53 | +0,74 | **+0,79 (+0,51 / +1,07)** |
| M1, + sağlık ve zayıflık | +0,86 | +0,40 | +0,80 | **+0,77 (+0,49 / +1,05)** |
| M2, M1 + beslenme (n = 22.637) | +0,81 | +0,46 | +0,77 | +0,75 (+0,46 / +1,03) |
| R, yalnız sağlıklılar (n = 9.263) | +0,42 | +0,24 | +0,63 | **+0,55 (+0,09 / +1,01)** |
| M1, ilaç kullananlar hariç | +0,76 | +0,35 | +0,62 | +0,64 (+0,36 / +0,93) |

2017-2018 tek başına hiçbir modelde anlamlı değil; önceden de değildi.

## Neden açıklamıyor?

İtirazın ilk yarısı doğru: C vitamini düşük olanlar gerçekten daha hasta. Örneğin 2003-2006'da sağlığını orta ya da kötü bulanların payı en düşük grupta %25, 0,4-1,2 grubunda %17. İkinci yarısı tutmuyor. Bu veride iltihap, kötü sağlık ve hastane yatışı **daha yüksek** ürik asitle birlikte gidiyor. Yani hastalık ürik asidi düşürmüyor, çoğunlukla artışı gizleyen yönde çalışıyor. İtiraz yönünde belirgin çalışan iki gösterge var: düşük albümin ve diyabet, ikisi de daha düşük ürik asitle birlikte. Albümin tek başına artışı %7 küçülttü; kan şekeri H4'te ayrıca sınanmış ve artışı açıklamamıştı. (Katsayılar planda yoktu, sonradan bakıldı: `sonuc_saglik_katsayi.txt`.)

## Ne anlama gelmiyor?

- Nedensellik kanıtı değil. Yalnız **ölçülmüş** hastalık ve zayıflık sınandı.
- Hastalık bilgisi beyana dayanıyor. Ölçülmemiş bir etken ya da böbrekte ortak kayıp hâlâ mümkün.
- Sağlıklılarda tahmin %30 daha küçük ve alt sınırı sıfıra yakın. "Sağlıklılarda da aynı büyüklükte" denemez.
- Plan OSF'ye kaydedilmedi. Makalede "sonuçlar bilindikten sonra planlanan, analizden önce yerelde mühürlenen sağlamlık kontrolü" diye yazılmalı.

## Denetim

Ayrı yazılmış kod (`kod/saglik_bagimsiz.py`; projeden kod almaz, hata payını PSU çıkarma yöntemiyle hesaplar) aynı kişi sayılarını ve aynı eğimleri verdi: M0 +0,787, M1 +0,767, R +0,551. İlk çalıştırmada sağlıklı grupta 43 kişilik fark vardı. Neden, denetim kodunda tam %10 kilo kaybının yuvarlama yüzünden %10'un altında sayılmasıydı; denetim kodu düzeltildi, ana kod değişmedi. Plan ve kod mühürleri analizden sonra yeniden kontrol edildi, değişmemiş.

Yeni indirilen dosyalar: `veri/saglik/`, CDC'nin sitesinden 21 NHANES anket dosyası (`kod/indir_saglik.sh`).
