# 🚀 Dipten Dönüş Raporu — 15.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 615 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %12.8'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 29.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| BTC son 24s % | 0.501 | -0.613 | +0.58 | +0.24 | ✓ |
| OI değişimi son 24s % | -5.819 | -3.476 | -0.46 | -0.25 | ✓ |
| OI değişimi dipten önceki 72s % | -10.294 | -8.279 | -0.38 | -0.01 | ✗ |
| 30 günlük tepeden düşüş % | -32.507 | -35.484 | +0.37 | -0.71 | ✗ |
| BTC son 7g % | -1.149 | -2.109 | +0.33 | -0.71 | ✗ |
| Dipten bu yana saat | 4.5 | 3.0 | +0.32 | -0.03 | ✗ |
| RSI(14s) tetikte | 45.459 | 42.571 | +0.31 | +0.12 | ✓ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | -0.25 | +0.53 | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.25 | +0.37 | ✗ |
| Stop mesafesi % | 4.074 | 4.092 | +0.25 | +0.92 | ✓ |
| Top trader L/S | 2.16 | 2.075 | -0.21 | -0.13 | ✓ |
| Global L/S 24s değişim | -0.08 | -0.028 | -0.12 | +0.07 | ✗ |
| Son 24s agresif alım oranı | 0.474 | 0.479 | -0.12 | -0.30 | ✓ |
| Dip mumunun alt fitil oranı | 0.402 | 0.433 | -0.12 | -0.52 | ✓ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 185 işlem, kazanma %33.5, ort -0.212R, 3x ort ROE %-2.04, PF 0.77

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| RSI(14s) tetikte ≤ 33.6 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.22 VE Dip mumunun alt fitil oranı ≥ 0.246 | 0.475 (45, %13.3) | 35 / %28.6 / -0.438 / 0.36 | %-6.24 | %-10.39 |
| RSI(14s) tetikte ≤ 33.6 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.22 VE 30 günlük tepeden düşüş % ≤ -31.1 | 0.393 (49, %14.3) | 35 / %25.7 / -0.488 / 0.32 | %-6.73 | %-11.21 |
| RSI(14s) tetikte ≤ 33.6 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.22 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0242 | 0.395 (44, %15.9) | 31 / %29.0 / -0.419 / 0.38 | %-5.96 | %-9.94 |
| Son 24s hacim / önceki 7g ort. ≥ 1.51 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Dip mumunun alt fitil oranı ≤ 0.429 | 0.391 (35, %31.4) | 8 / %62.5 / 0.631 / 2.76 | %8.26 | %13.77 |
| RSI(14s) tetikte ≤ 33.6 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.22 | 0.289 (58, %12.1) | 37 / %27.0 / -0.47 / 0.33 | %-6.5 | %-10.84 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| RSI(14s) tetikte ≤ 33.6 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.22 VE Dip mumunun alt fitil oranı ≥ 0.246 | 0.475 (45) | 35 / -0.438 / 0.36 |
| OI değişimi dipten önceki 72s % ≤ -14.2 VE Agresif alım değişimi (24s - önceki 72s) ≤ -0.00747 VE 30 günlük tepeden düşüş % ≤ -31.1 | 0.497 (35) | 50 / -0.085 / 1.02 |
| OI değişimi dipten önceki 72s % ≤ -14.2 VE 30 günlük tepeden düşüş % ≤ -34.9 VE Dip mumunun alt fitil oranı ≥ 0.246 | 0.444 (40) | 112 / -0.209 / 0.83 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- SHELL 13.11.2026 03:00: dipten +%172.5 (öncesinde 30g tepeden %-34.9, RVOL 1.36, OI 72s %-4.9, funding 0.005)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- SHELL 08.11.2026 21:00: dipten +%165.9 (öncesinde 30g tepeden %-33.2, RVOL 0.69, OI 72s %-0.9, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- ACT 03.12.2026 09:00: dipten +%102.8 (öncesinde 30g tepeden %-49.8, RVOL 1.54, OI 72s %24.5, funding None)
- LSK 25.10.2026 08:00: dipten +%98.2 (öncesinde 30g tepeden %-57.0, RVOL 1.4, OI 72s %-14.8, funding 0.0047)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- JOE 05.12.2026 13:00: dipten +%85.7 (öncesinde 30g tepeden %-52.0, RVOL 2.36, OI 72s %-20.6, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- CHIP: dip 0.01665, şimdi 0.01674 (5 saat önce tetik), 30g düşüş %-50.3, RVOL 1.36
- NEAR: dip 2.248, şimdi 2.317 (6 saat önce tetik), 30g düşüş %-36.8, RVOL 1.49 · 🔥 CoinGecko trend
- LINK: dip 6.737, şimdi 7.053 (6 saat önce tetik), 30g düşüş %-30.7, RVOL 1.54 · ✅ kurala uyuyor
- ONDO: dip 0.1978, şimdi 0.2025 (6 saat önce tetik), 30g düşüş %-37.2, RVOL 1.39
- KITE: dip 0.0598, şimdi 0.0602 (6 saat önce tetik), 30g düşüş %-59.5, RVOL 0.77 · ✅ kurala uyuyor
- WIF: dip 0.1016, şimdi 0.0987 (6 saat önce tetik), 30g düşüş %-30.6, RVOL 2.06
- PENDLE: dip 0.859, şimdi 0.861 (6 saat önce tetik), 30g düşüş %-42.3, RVOL 1.56 · ✅ kurala uyuyor
- BNCB: dip 2.23, şimdi 2.3 (6 saat önce tetik), 30g düşüş %-41.8, RVOL 1.51
- ZEC: dip 607.8, şimdi 615.2 (8 saat önce tetik), 30g düşüş %-38.2, RVOL 1.57 · ✅ kurala uyuyor · 🔥 CoinGecko trend
- PENGU: dip 0.002925, şimdi 0.003053 (9 saat önce tetik), 30g düşüş %-42.5, RVOL 1.41 · 🔥 CoinGecko trend
- NIGHT: dip 0.03377, şimdi 0.03446 (10 saat önce tetik), 30g düşüş %-42.4, RVOL 1.51
- WLFI: dip 0.006, şimdi 0.0062 (10 saat önce tetik), 30g düşüş %-87.5, RVOL 1.34
- EWYB: dip 119.06, şimdi 119.58 (13 saat önce tetik), 30g düşüş %-24.8, RVOL 1.05
- ZRO: dip 0.584, şimdi 0.618 (14 saat önce tetik), 30g düşüş %-62.2, RVOL 0.74
- ETHFI: dip 0.3241, şimdi 0.3411 (14 saat önce tetik), 30g düşüş %-40.5, RVOL 1.64
- ZAMA: dip 0.03441, şimdi 0.03322 (38 saat önce tetik), 30g düşüş %-46.2, RVOL 1.5
- MANTRA: dip 0.00119, şimdi 0.00128 (39 saat önce tetik), 30g düşüş %-68.0, RVOL 2.29 · ✅ kurala uyuyor
- WLFI: dip 0.0062, şimdi 0.0062 (39 saat önce tetik), 30g düşüş %-87.2, RVOL 0.89

CoinGecko'da şu an trend olanlar: PENGU, VVV, SOL, PNUT, HYPE, STRK, ZEC, SUI, BTC, NEAR, PUMP, PONS, ARB, PEARL, ETH

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 16)

- Tümü: 387 dip, %21.4 başarılı dönüş, ort -0.006R
- Kurala uyanlar: 28 dip, %17.9 başarılı, ort -0.139R
- İnternette trend olan (CoinGecko): 35 dip, %14.3 başarılı, ort -0.166R · trend olmayan: 352 dip, %22.2, ort 0.01R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.