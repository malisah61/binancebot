# 🚀 Dipten Dönüş Raporu — 23.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 656 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %10.2'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| OI değişimi son 24s % | -6.366 | -3.511 | -0.73 | -0.22 | ✓ |
| Dibe son 24s'te düşüş % | -10.448 | -9.398 | -0.58 | -0.60 | ✓ |
| Stop mesafesi % | 4.399 | 4.049 | +0.56 | +0.77 | ✓ |
| BTC son 7g % | -2.67 | -2.109 | -0.53 | -0.40 | ✓ |
| OI değişimi dipten önceki 72s % | -11.143 | -8.986 | -0.40 | -0.10 | ✗ |
| Global L/S | 1.639 | 1.253 | +0.37 | -0.14 | ✗ |
| BTC son 24s % | 0.101 | -0.625 | -0.34 | +0.17 | ✗ |
| Top trader L/S | 2.112 | 2.088 | -0.28 | -0.06 | ✗ |
| Global L/S 24s değişim | -0.04 | -0.029 | +0.23 | -0.06 | ✗ |
| Funding (son) | 0.005 | 0.004 | +0.19 | -0.99 | ✗ |
| Agresif alım değişimi (24s - önceki 72s) | -0.004 | -0.008 | +0.16 | -0.08 | ✗ |
| Dipten bu yana saat | 3.0 | 3.0 | -0.14 | +0.08 | ✗ |
| Dip mumunun alt fitil oranı | 0.5 | 0.433 | +0.14 | -0.49 | ✗ |
| 30 günlük tepeden düşüş % | -37.355 | -35.346 | -0.08 | -0.62 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 201 işlem, kazanma %35.3, ort -0.113R, 3x ort ROE %-0.89, PF 0.9

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Stop mesafesi % ≥ 4.35 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.797 VE Dipten bu yana saat ≤ 3 | 0.397 (38, %15.8) | 17 / %29.4 / -0.241 / 0.79 | %-2.23 | %-3.71 |
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.244 VE Son 24s agresif alım oranı ≥ 0.461 | 0.324 (53, %9.4) | 95 / %28.4 / -0.325 / 0.66 | %-3.06 | %-5.1 |
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.323 VE Likidite avı (7g dibin altına fitil, üstünde kapanış) ≤ 0 | 0.333 (44, %6.8) | 57 / %21.1 / -0.485 / 0.55 | %-4.43 | %-7.39 |
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.323 | 0.221 (55, %7.3) | 86 / %29.1 / -0.309 / 0.71 | %-2.61 | %-4.36 |
| RSI(14s) tetikte ≤ 33.5 VE Son 24s agresif alım oranı ≥ 0.461 | 0.164 (66, %7.6) | 107 / %29.9 / -0.265 / 0.72 | %-2.51 | %-4.19 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.244 VE Son 24s agresif alım oranı ≥ 0.461 | 0.324 (53) | 95 / -0.325 / 0.66 |
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.323 VE Likidite avı (7g dibin altına fitil, üstünde kapanış) ≤ 0 | 0.333 (44) | 57 / -0.485 / 0.55 |
| RSI(14s) tetikte ≤ 33.5 VE Dip mumunun alt fitil oranı ≥ 0.323 VE 30 günlük tepeden düşüş % ≤ -28.9 | 0.302 (49) | 85 / -0.301 / 0.72 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- BMT 18.10.2026 20:00: dipten +%216.5 (öncesinde 30g tepeden %-29.2, RVOL 0.76, OI 72s %-8.8, funding 0.005)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- TREE 18.10.2026 19:00: dipten +%109.4 (öncesinde 30g tepeden %-30.0, RVOL 1.06, OI 72s %-13.3, funding 0.0012)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- HUMA 14.11.2026 21:00: dipten +%70.7 (öncesinde 30g tepeden %-80.2, RVOL 0.73, OI 72s %-14.0, funding -0.0302)
- KAT 05.12.2026 13:00: dipten +%69.6 (öncesinde 30g tepeden %-51.1, RVOL 2.18, OI 72s %-38.0, funding None)

## Şu an dipten dönen coinler (son 48 saat)

- POL: dip 0.05326, şimdi 0.05608 (9 saat önce tetik), 30g düşüş %-33.8, RVOL 0.97
- ZEC: dip 588.3, şimdi 711.6 (10 saat önce tetik), 30g düşüş %-40.2, RVOL 1.42 · ✅ kurala uyuyor · 🔥 CoinGecko trend
- GALA: dip 0.000738, şimdi 0.000815 (11 saat önce tetik), 30g düşüş %-49.3, RVOL 1.05
- ZAMA: dip 0.02805, şimdi 0.02991 (11 saat önce tetik), 30g düşüş %-55.4, RVOL 1.09 · ✅ kurala uyuyor
- NEAR: dip 2.078, şimdi 2.14 (19 saat önce tetik), 30g düşüş %-41.6, RVOL 0.67 · 🔥 CoinGecko trend
- WLFI: dip 0.0059, şimdi 0.0064 (27 saat önce tetik), 30g düşüş %-86.7, RVOL 0.74
- FET: dip 0.0773, şimdi 0.08 (28 saat önce tetik), 30g düşüş %-41.3, RVOL 0.86 · 🔥 CoinGecko trend
- W: dip 0.00592, şimdi 0.00625 (37 saat önce tetik), 30g düşüş %-40.4, RVOL 1.01
- SOXSB: dip 31.77, şimdi 39.66 (41 saat önce tetik), 30g düşüş %-61.2, RVOL 0.72 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: ZEC, BTC, ALGO, ONDO, LIT, VVV, SOL, KAS, FET, STRK, TAO, LINK, NEAR, SUI, MON

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 11)

- Tümü: 419 dip, %23.4 başarılı dönüş, ort 0.046R
- Kurala uyanlar: 32 dip, %18.8 başarılı, ort -0.148R
- İnternette trend olan (CoinGecko): 40 dip, %12.5 başarılı, ort -0.149R · trend olmayan: 379 dip, %24.5, ort 0.066R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.