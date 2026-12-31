# 🚀 Dipten Dönüş Raporu — 31.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 639 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %8.6'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 5.038 | 4.06 | +1.20 | +0.61 | ✓ |
| Dibe son 24s'te düşüş % | -14.93 | -9.364 | -0.92 | -0.37 | ✓ |
| Hacim eğilimi (son 3g / önceki 7g) | 1.025 | 0.938 | +0.92 | -0.10 | ✗ |
| 30 günlük tepeden düşüş % | -39.283 | -35.012 | -0.59 | -0.27 | ✓ |
| Son 24s hacim / önceki 7g ort. | 1.057 | 1.068 | +0.49 | +0.22 | ✓ |
| Funding (son) | 0.005 | 0.004 | -0.47 | None | ✗ |
| BTC son 7g % | -3.676 | -2.237 | -0.41 | +0.04 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 1.092 | 1.045 | +0.40 | +0.36 | ✓ |
| RSI(14s) tetikte | 37.758 | 41.619 | -0.32 | +0.24 | ✗ |
| BTC son 24s % | -1.646 | -1.082 | -0.32 | +0.23 | ✗ |
| Top trader L/S | 2.103 | 2.124 | -0.20 | -0.07 | ✗ |
| Dipten bu yana saat | 2.0 | 3.0 | -0.20 | -0.16 | ✓ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.19 | +0.04 | ✗ |
| Dip mumunun alt fitil oranı | 0.543 | 0.458 | +0.18 | -0.43 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 193 işlem, kazanma %35.8, ort -0.103R, 3x ort ROE %-0.74, PF 0.91

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Dipten bu yana saat ≤ 3 VE Dip mumunun alt fitil oranı ≤ 0.344 | 0.485 (46, %2.2) | 12 / %41.7 / 0.205 / 1.5 | %3.81 | %6.35 |
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0247 | 0.543 (36, %2.8) | 7 / %71.4 / 1.081 / 4.07 | %11.6 | %19.34 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Dipten bu yana saat ≤ 3 VE Son 24s hacim / önceki 7g ort. ≥ 0.76 | 0.464 (37, %5.4) | 44 / %20.5 / -0.494 / 0.41 | %-6.65 | %-11.09 |
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Dibe son 24s'te düşüş % ≥ -13.5 | 0.43 (40, %2.5) | 3 / %33.3 / -0.442 / 0.29 | %-6.25 | %-10.41 |
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.938 | 0.438 (36, %2.8) | 5 / %60.0 / 0.627 / 3.22 | %11.73 | %19.56 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0247 | 0.543 (36) | 7 / 1.081 / 4.07 |
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE OI değişimi son 24s % ≥ -8.99 | 0.493 (37) | 8 / 1.226 / 6.08 |
| Dip mumunun alt fitil oranı ≤ 0.265 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.928 VE Dibe son 24s'te düşüş % ≥ -13.5 | 0.43 (40) | 3 / -0.442 / 0.29 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ACT 03.12.2026 09:00: dipten +%102.8 (öncesinde 30g tepeden %-49.8, RVOL 1.54, OI 72s %24.5, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- PORTAL 03.12.2026 09:00: dipten +%81.4 (öncesinde 30g tepeden %-50.9, RVOL 1.99, OI 72s %197.3, funding None)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- ACT 01.12.2026 00:00: dipten +%62.5 (öncesinde 30g tepeden %-44.5, RVOL 1.12, OI 72s %45.5, funding -0.059)
- MARSCOIN 01.12.2026 00:00: dipten +%56.4 (öncesinde 30g tepeden %-76.2, RVOL 0.96, OI 72s %-35.0, funding 0.005)
- ZEC 22.12.2026 18:00: dipten +%52.2 (öncesinde 30g tepeden %-57.9, RVOL 1.33, OI 72s %-4.1, funding None)
- CETUS 15.09.2026 18:00: dipten +%51.2 (öncesinde 30g tepeden %-34.3, RVOL 1.21, OI 72s %None, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- FET: dip 0.0702, şimdi 0.074 (7 saat önce tetik), 30g düşüş %-44.1, RVOL 1.57
- ONDO: dip 0.138, şimdi 0.1457 (11 saat önce tetik), 30g düşüş %-52.4, RVOL 0.96
- ETHFI: dip 0.314, şimdi 0.3354 (25 saat önce tetik), 30g düşüş %-34.2, RVOL 1.29

CoinGecko'da şu an trend olanlar: ZEC, STRK, MAGMA, BTC, TAO, NEAR, SOL, POPCAT, VVV, QNT, XPL, ETH, ENJ, AERO, SKYAI

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 5)

- Tümü: 439 dip, %24.1 başarılı dönüş, ort 0.076R
- Kurala uyanlar: 37 dip, %21.6 başarılı, ort -0.118R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 396 dip, %25.3, ort 0.102R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.