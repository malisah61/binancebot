# 🚀 Dipten Dönüş Raporu — 17.12.2026

119 coin, son 120 gün, 1 saatlik mumlar. 601 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %10.3'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.245 | 4.069 | +0.60 | +0.95 | ✓ |
| Dibe son 24s'te düşüş % | -10.758 | -9.58 | -0.35 | -1.08 | ✓ |
| Dipten bu yana saat | 3.0 | 3.0 | +0.27 | -0.06 | ✗ |
| Top trader L/S | 2.2 | 2.131 | -0.27 | -0.06 | ✗ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | -0.19 | +0.25 | ✗ |
| Agresif alım değişimi (24s - önceki 72s) | -0.007 | -0.007 | +0.19 | -0.08 | ✗ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.994 | 0.935 | +0.17 | +0.37 | ✓ |
| OI değişimi son 24s % | -6.366 | -4.022 | -0.17 | -0.36 | ✓ |
| Global L/S 24s değişim | -0.062 | -0.029 | +0.16 | -0.45 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.16 | None | ✗ |
| BTC son 7g % | -2.237 | -2.237 | +0.15 | -0.85 | ✗ |
| 30 günlük tepeden düşüş % | -36.643 | -36.168 | -0.14 | -0.44 | ✓ |
| OI değişimi dipten önceki 72s % | -10.787 | -8.801 | -0.13 | -0.03 | ✗ |
| Son 24s agresif alım oranı | 0.483 | 0.479 | +0.12 | -0.09 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 181 işlem, kazanma %32.0, ort -0.243R, 3x ort ROE %-2.78, PF 0.69

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE Dibe son 24s'te düşüş % ≤ -6.69 | 0.469 (56, %12.5) | 43 / %25.6 / -0.365 / 0.53 | %-4.91 | %-8.18 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE Dip mumunun alt fitil oranı ≤ 0.436 | 0.496 (48, %8.3) | 18 / %33.3 / -0.107 / 0.96 | %-0.35 | %-0.58 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE 30 günlük tepeden düşüş % ≤ -36.2 | 0.465 (39, %12.8) | 46 / %23.9 / -0.408 / 0.49 | %-5.37 | %-8.95 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 | 0.321 (74, %9.5) | 48 / %22.9 / -0.434 / 0.47 | %-5.66 | %-9.44 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dip mumunun alt fitil oranı ≤ 0.321 | 0.262 (54, %7.4) | 12 / %50.0 / 0.476 / 1.95 | %6.51 | %10.86 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE Dibe son 24s'te düşüş % ≤ -6.69 | 0.469 (56) | 43 / -0.365 / 0.53 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE Dip mumunun alt fitil oranı ≤ 0.436 | 0.496 (48) | 18 / -0.107 / 0.96 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 VE Global L/S ≥ 0.997 | 0.481 (44) | 25 / -0.423 / 0.44 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- WOO 05.12.2026 13:00: dipten +%150.9 (öncesinde 30g tepeden %-50.2, RVOL 2.37, OI 72s %-8.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- LSK 25.10.2026 08:00: dipten +%98.2 (öncesinde 30g tepeden %-57.0, RVOL 1.4, OI 72s %-14.8, funding 0.0047)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- RARE 13.11.2026 03:00: dipten +%88.9 (öncesinde 30g tepeden %-39.9, RVOL 1.62, OI 72s %0.3, funding 0.005)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- SPK 19.08.2026 07:00: dipten +%86.2 (öncesinde 30g tepeden %-28.5, RVOL 1.4, OI 72s %None, funding 0.005)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- PORTAL 03.12.2026 09:00: dipten +%81.4 (öncesinde 30g tepeden %-50.9, RVOL 1.99, OI 72s %197.3, funding None)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)

## Şu an dipten dönen coinler (son 48 saat)

- ZAMA: dip 0.02992, şimdi 0.03129 (4 saat önce tetik), 30g düşüş %-53.3, RVOL 0.84
- PLUME: dip 0.00729, şimdi 0.00792 (6 saat önce tetik), 30g düşüş %-40.5, RVOL 2.03
- W: dip 0.00629, şimdi 0.00656 (6 saat önce tetik), 30g düşüş %-36.7, RVOL 2.94
- DASH: dip 25.47, şimdi 27.5 (7 saat önce tetik), 30g düşüş %-34.6, RVOL 1.4
- RENDER: dip 0.945, şimdi 1.004 (10 saat önce tetik), 30g düşüş %-36.8, RVOL 1.06
- LUMIA: dip 0.0324, şimdi 0.0332 (11 saat önce tetik), 30g düşüş %-58.6, RVOL 2.62
- ICP: dip 1.311, şimdi 1.418 (11 saat önce tetik), 30g düşüş %-48.9, RVOL 1.48
- RARE: dip 0.00866, şimdi 0.00928 (33 saat önce tetik), 30g düşüş %-52.8, RVOL 1.64
- CHIP: dip 0.01665, şimdi 0.01684 (40 saat önce tetik), 30g düşüş %-50.3, RVOL 1.36
- NEAR: dip 2.248, şimdi 2.308 (41 saat önce tetik), 30g düşüş %-36.8, RVOL 1.49
- LINK: dip 6.737, şimdi 7.394 (41 saat önce tetik), 30g düşüş %-30.7, RVOL 1.54 · 🔥 CoinGecko trend
- ONDO: dip 0.1978, şimdi 0.208 (41 saat önce tetik), 30g düşüş %-37.2, RVOL 1.39
- RED: dip 0.0656, şimdi 0.07717 (41 saat önce tetik), 30g düşüş %-43.2, RVOL 1.81
- BNCB: dip 2.23, şimdi 2.44 (41 saat önce tetik), 30g düşüş %-41.8, RVOL 1.51
- PENDLE: dip 0.859, şimdi 0.849 (41 saat önce tetik), 30g düşüş %-42.3, RVOL 1.56
- WIF: dip 0.1016, şimdi 0.1063 (41 saat önce tetik), 30g düşüş %-30.6, RVOL 2.06
- KITE: dip 0.0598, şimdi 0.0598 (41 saat önce tetik), 30g düşüş %-59.5, RVOL 0.77
- RVN: dip 0.000523, şimdi 0.000562 (42 saat önce tetik), 30g düşüş %-53.6, RVOL 1.65
- ZEC: dip 607.8, şimdi 659.9 (43 saat önce tetik), 30g düşüş %-38.2, RVOL 1.57 · 🔥 CoinGecko trend
- PENGU: dip 0.002925, şimdi 0.003225 (44 saat önce tetik), 30g düşüş %-42.5, RVOL 1.41
- WLFI: dip 0.006, şimdi 0.0062 (45 saat önce tetik), 30g düşüş %-87.5, RVOL 1.34

CoinGecko'da şu an trend olanlar: NOT, BTC, HYPE, PONS, GEN, LIT, SOL, LINK, VVV, ARB, INIT, ZEC, ENA, UNI, SHIB

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 17)

- Tümü: 398 dip, %21.4 başarılı dönüş, ort -0.017R
- Kurala uyanlar: 31 dip, %16.1 başarılı, ort -0.225R
- İnternette trend olan (CoinGecko): 37 dip, %13.5 başarılı, ort -0.213R · trend olmayan: 361 dip, %22.2, ort 0.003R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.