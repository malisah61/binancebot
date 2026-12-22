# 🚀 Dipten Dönüş Raporu — 22.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 642 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %10.0'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.31 | 4.053 | +0.42 | +0.73 | ✓ |
| OI değişimi son 24s % | -7.05 | -3.521 | -0.39 | +0.04 | ✗ |
| Dibe son 24s'te düşüş % | -10.103 | -9.43 | -0.37 | -0.72 | ✓ |
| 30 günlük tepeden düşüş % | -39.745 | -36.023 | -0.32 | -0.68 | ✓ |
| OI değişimi dipten önceki 72s % | -11.989 | -8.801 | -0.31 | +0.20 | ✗ |
| BTC son 7g % | -2.67 | -2.228 | -0.27 | -0.15 | ✓ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.24 | +0.02 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.17 | -1.10 | ✗ |
| Dipten bu yana saat | 3.0 | 3.0 | -0.15 | -0.09 | ✗ |
| Top trader L/S | 2.392 | 2.214 | -0.14 | -0.11 | ✓ |
| Son 24s agresif alım oranı | 0.479 | 0.478 | -0.14 | -0.32 | ✓ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.861 | 0.938 | -0.09 | +0.12 | ✗ |
| Global L/S 24s değişim | -0.054 | -0.03 | -0.08 | -0.00 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.932 | 1.01 | -0.06 | +0.56 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 194 işlem, kazanma %35.6, ort -0.132R, 3x ort ROE %-1.34, PF 0.85

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| RSI(14s) tetikte ≤ 33.4 VE Dipten bu yana saat ≤ 1 VE Son 24s hacim / önceki 7g ort. ≥ 0.78 | 0.382 (43, %11.6) | 32 / %37.5 / -0.086 / 0.8 | %-1.73 | %-2.89 |
| RSI(14s) tetikte ≤ 33.4 VE Agresif alım değişimi (24s - önceki 72s) ≤ -0.0166 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.686 | 0.387 (37, %8.1) | 20 / %45.0 / 0.138 / 1.33 | %2.22 | %3.69 |
| RSI(14s) tetikte ≤ 33.4 VE Dipten bu yana saat ≤ 1 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.686 | 0.329 (41, %12.2) | 36 / %33.3 / -0.232 / 0.63 | %-3.44 | %-5.73 |
| RSI(14s) tetikte ≤ 33.4 VE Agresif alım değişimi (24s - önceki 72s) ≤ -0.0166 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 | 0.34 (37, %8.1) | 13 / %53.8 / 0.494 / 2.14 | %6.45 | %10.75 |
| RSI(14s) tetikte ≤ 33.4 VE 30 günlük tepeden düşüş % ≤ -31.5 | 0.247 (69, %10.1) | 102 / %32.4 / -0.186 / 0.79 | %-1.9 | %-3.17 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| RSI(14s) tetikte ≤ 33.4 VE Dibe son 24s'te düşüş % ≤ -13.1 VE Funding (son) ≤ 0.005 | 0.39 (49) | 21 / -0.237 / 0.85 |
| RSI(14s) tetikte ≤ 33.4 VE Dipten bu yana saat ≤ 1 VE Son 24s hacim / önceki 7g ort. ≥ 0.78 | 0.382 (43) | 32 / -0.086 / 0.8 |
| RSI(14s) tetikte ≤ 33.4 VE Dipten bu yana saat ≤ 1 VE Funding (son) ≤ 0.005 | 0.398 (39) | 6 / 0.059 / 1.36 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- BMT 18.10.2026 20:00: dipten +%216.5 (öncesinde 30g tepeden %-29.2, RVOL 0.76, OI 72s %-8.8, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- TREE 18.10.2026 19:00: dipten +%109.4 (öncesinde 30g tepeden %-30.0, RVOL 1.06, OI 72s %-13.3, funding 0.0012)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- HUMA 14.11.2026 21:00: dipten +%70.7 (öncesinde 30g tepeden %-80.2, RVOL 0.73, OI 72s %-14.0, funding -0.0302)
- KAT 05.12.2026 13:00: dipten +%69.6 (öncesinde 30g tepeden %-51.1, RVOL 2.18, OI 72s %-38.0, funding None)
- KAT 17.10.2026 21:00: dipten +%62.5 (öncesinde 30g tepeden %-26.7, RVOL 0.94, OI 72s %-8.4, funding 0.005)
- CFG 25.11.2026 01:00: dipten +%62.3 (öncesinde 30g tepeden %-61.3, RVOL 0.74, OI 72s %-9.5, funding -0.0047)

## Şu an dipten dönen coinler (son 48 saat)

- JTO: dip 0.1346, şimdi 0.1369 (2 saat önce tetik), 30g düşüş %-48.4, RVOL 1.17
- WLFI: dip 0.0059, şimdi 0.0061 (3 saat önce tetik), 30g düşüş %-86.7, RVOL 0.74
- FET: dip 0.0773, şimdi 0.0797 (4 saat önce tetik), 30g düşüş %-41.3, RVOL 0.86 · 🔥 CoinGecko trend
- SOXSB: dip 31.77, şimdi 35.87 (17 saat önce tetik), 30g düşüş %-61.2, RVOL 0.72
- BLUR: dip 0.00269, şimdi 0.00276 (18 saat önce tetik), 30g düşüş %-76.7, RVOL 3.68
- ONDO: dip 0.1818, şimdi 0.15 (27 saat önce tetik), 30g düşüş %-42.3, RVOL 3.24 · ✅ kurala uyuyor · 🔥 CoinGecko trend

CoinGecko'da şu an trend olanlar: ONDO, BTC, SOL, NEAR, BTW, SUI, STRK, FET, PEARL, AERO, HOME, INIT, PEPE, INJ, VIRTUAL

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 10)

- Tümü: 414 dip, %23.2 başarılı dönüş, ort 0.031R
- Kurala uyanlar: 32 dip, %18.8 başarılı, ort -0.148R
- İnternette trend olan (CoinGecko): 39 dip, %12.8 başarılı, ort -0.209R · trend olmayan: 375 dip, %24.3, ort 0.056R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.