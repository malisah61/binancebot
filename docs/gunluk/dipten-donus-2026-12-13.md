# 🚀 Dipten Dönüş Raporu — 13.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 591 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %14.4'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 29.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| BTC son 7g % | -0.184 | -2.237 | +0.97 | -0.93 | ✗ |
| BTC son 24s % | 0.501 | -0.529 | +0.83 | +0.14 | ✓ |
| Dipten bu yana saat | 5.0 | 3.0 | +0.57 | +0.04 | ✗ |
| RSI(14s) tetikte | 49.493 | 42.319 | +0.55 | +0.09 | ✗ |
| 30 günlük tepeden düşüş % | -30.1 | -35.203 | +0.43 | -0.58 | ✗ |
| OI değişimi son 24s % | -6.672 | -3.495 | -0.36 | +0.02 | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.32 | +0.30 | ✗ |
| Global L/S 24s değişim | -0.08 | -0.03 | -0.30 | -0.16 | ✓ |
| Dibe son 24s'te düşüş % | -6.762 | -9.039 | +0.28 | -0.91 | ✗ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | -0.27 | +0.37 | ✗ |
| Dip mumunun alt fitil oranı | 0.379 | 0.446 | -0.23 | -0.56 | ✓ |
| OI değişimi dipten önceki 72s % | -9.642 | -8.189 | -0.12 | +0.13 | ✗ |
| Son 24s agresif alım oranı | 0.474 | 0.477 | -0.10 | -0.12 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.008 | -0.009 | +0.10 | +0.07 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 178 işlem, kazanma %35.4, ort -0.15R, 3x ort ROE %-1.19, PF 0.86

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Son 24s hacim / önceki 7g ort. ≤ 0.799 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Dip mumunun alt fitil oranı ≤ 0.64 | 0.366 (47, %17.0) | 27 / %11.1 / -0.776 / 0.14 | %-9.29 | %-15.49 |
| Son 24s hacim / önceki 7g ort. ≤ 0.799 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0239 | 0.377 (42, %11.9) | 34 / %11.8 / -0.775 / 0.13 | %-9.61 | %-16.02 |
| Son 24s hacim / önceki 7g ort. ≤ 0.799 VE Agresif alım değişimi (24s - önceki 72s) ≤ -0.00881 | 0.272 (45, %15.6) | 4 / %25.0 / -0.586 / 0.25 | %-7.31 | %-12.18 |
| Son 24s hacim / önceki 7g ort. ≤ 0.799 VE Son 24s agresif alım oranı ≥ 0.477 | 0.301 (36, %16.7) | 34 / %11.8 / -0.775 / 0.13 | %-9.73 | %-16.22 |
| RSI(14s) tetikte ≤ 33.5 | 0.06 (83, %10.8) | 104 / %30.8 / -0.243 / 0.74 | %-2.33 | %-3.89 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Funding (son) ≤ -0.00505 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Dipten bu yana saat ≥ 2 | 0.504 (34) | 3 / 0.14 / 1.33 |
| Funding (son) ≤ -0.00505 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Stop mesafesi % ≥ 3.68 | 0.428 (37) | 3 / 0.642 / 3.37 |
| Funding (son) ≤ -0.00505 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 | 0.35 (44) | 5 / 0.324 / 2.12 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- SHELL 13.11.2026 03:00: dipten +%172.5 (öncesinde 30g tepeden %-34.9, RVOL 1.36, OI 72s %-4.9, funding 0.005)
- SHELL 08.11.2026 21:00: dipten +%165.9 (öncesinde 30g tepeden %-33.2, RVOL 0.69, OI 72s %-0.9, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- WOO 05.12.2026 13:00: dipten +%150.9 (öncesinde 30g tepeden %-50.2, RVOL 2.37, OI 72s %-8.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- ACT 03.12.2026 09:00: dipten +%102.8 (öncesinde 30g tepeden %-49.8, RVOL 1.54, OI 72s %24.5, funding None)
- UMA 05.12.2026 13:00: dipten +%92.1 (öncesinde 30g tepeden %-49.5, RVOL 2.3, OI 72s %-23.8, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- SPK 19.08.2026 07:00: dipten +%86.2 (öncesinde 30g tepeden %-28.5, RVOL 1.4, OI 72s %None, funding 0.005)
- JOE 05.12.2026 13:00: dipten +%85.7 (öncesinde 30g tepeden %-52.0, RVOL 2.36, OI 72s %-20.6, funding None)

## Şu an dipten dönen coinler (son 48 saat)

- MOVR: dip 0.316, şimdi 0.314 (7 saat önce tetik), 30g düşüş %-69.6, RVOL 0.93
- KITE: dip 0.0705, şimdi 0.0728 (8 saat önce tetik), 30g düşüş %-52.2, RVOL 3.07 · ✅ kurala uyuyor
- FF: dip 0.04019, şimdi 0.04064 (8 saat önce tetik), 30g düşüş %-62.3, RVOL 0.31 · ✅ kurala uyuyor
- NIGHT: dip 0.03865, şimdi 0.03836 (21 saat önce tetik), 30g düşüş %-34.1, RVOL 0.7 · ✅ kurala uyuyor
- NEAR: dip 2.498, şimdi 2.508 (36 saat önce tetik), 30g düşüş %-31.4, RVOL 0.47 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: PENGU, BTC, SUI, BTW, PI, KAS, SOL, PONS, LIT, ZEC, UNI, BP, HYPE, DOT, DRV

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 5)

- Tümü: 380 dip, %21.8 başarılı dönüş, ort 0.007R
- Kurala uyanlar: 23 dip, %21.7 başarılı, ort 0.054R
- İnternette trend olan (CoinGecko): 35 dip, %14.3 başarılı, ort -0.166R · trend olmayan: 345 dip, %22.6, ort 0.024R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.