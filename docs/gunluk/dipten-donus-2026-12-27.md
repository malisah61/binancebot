# 🚀 Dipten Dönüş Raporu — 27.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 638 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %13.2'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 30.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.285 | 4.053 | +0.59 | +0.81 | ✓ |
| 30 günlük tepeden düşüş % | -39.657 | -36.391 | -0.32 | -0.40 | ✓ |
| OI değişimi dipten önceki 72s % | -9.77 | -8.71 | -0.29 | +0.07 | ✗ |
| Dibe son 24s'te düşüş % | -10.451 | -9.671 | -0.28 | -0.70 | ✓ |
| BTC son 24s % | 0.101 | -0.522 | +0.28 | +0.09 | ✗ |
| Global L/S | 1.27 | 1.503 | -0.27 | +0.02 | ✗ |
| Top trader L/S | 2.177 | 2.017 | +0.23 | -0.21 | ✗ |
| Dip mumunun alt fitil oranı | 0.481 | 0.429 | +0.19 | -0.38 | ✗ |
| OI değişimi son 24s % | -5.819 | -3.841 | -0.19 | -0.01 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.96 | 1.014 | -0.17 | +0.89 | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.16 | +0.17 | ✗ |
| BTC son 7g % | -2.67 | -2.182 | -0.16 | -0.42 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.006 | -0.009 | +0.16 | -0.15 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.16 | -1.07 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 192 işlem, kazanma %38.0, ort -0.017R, 3x ort ROE %0.52, PF 1.06

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| 30 günlük tepeden düşüş % ≤ -45.5 VE Dipten bu yana saat ≤ 2 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.652 | 0.459 (44, %20.5) | 70 / %25.7 / -0.427 / 0.53 | %-4.94 | %-8.24 |
| RSI(14s) tetikte ≤ 33.3 VE Dip mumunun alt fitil oranı ≥ 0.323 VE Dipten bu yana saat ≤ 2 | 0.438 (45, %13.3) | 49 / %28.6 / -0.34 / 0.67 | %-3.02 | %-5.03 |
| 30 günlük tepeden düşüş % ≤ -45.5 VE Dipten bu yana saat ≤ 2 VE Son 24s agresif alım oranı ≥ 0.461 | 0.433 (46, %21.7) | 74 / %28.4 / -0.34 / 0.64 | %-3.66 | %-6.09 |
| 30 günlük tepeden düşüş % ≤ -45.5 VE Dipten bu yana saat ≤ 2 VE Stop mesafesi % ≥ 3.87 | 0.426 (44, %22.7) | 66 / %27.3 / -0.337 / 0.65 | %-3.8 | %-6.33 |
| 30 günlük tepeden düşüş % ≤ -45.5 VE Dipten bu yana saat ≤ 2 | 0.351 (56, %19.6) | 78 / %26.9 / -0.375 / 0.6 | %-4.18 | %-6.96 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| 30 günlük tepeden düşüş % ≤ -45.5 VE Dipten bu yana saat ≤ 2 VE Funding (son) ≥ -0.00641 | 0.607 (44) | 8 / 0.23 / 1.99 |
| 30 günlük tepeden düşüş % ≤ -45.5 VE Top trader L/S ≥ 2.02 | 0.554 (35) | 32 / -0.136 / 0.85 |
| 30 günlük tepeden düşüş % ≤ -45.5 VE Top trader L/S ≥ 2.02 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≥ 0 | 0.554 (35) | 32 / -0.136 / 0.85 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- BMT 18.10.2026 20:00: dipten +%216.5 (öncesinde 30g tepeden %-29.2, RVOL 0.76, OI 72s %-8.8, funding 0.005)
- SHELL 13.11.2026 03:00: dipten +%172.5 (öncesinde 30g tepeden %-34.9, RVOL 1.36, OI 72s %-4.9, funding 0.005)
- SHELL 08.11.2026 21:00: dipten +%165.9 (öncesinde 30g tepeden %-33.2, RVOL 0.69, OI 72s %-0.9, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- T 24.10.2026 15:00: dipten +%69.5 (öncesinde 30g tepeden %-25.6, RVOL 0.97, OI 72s %-14.0, funding 0.0012)
- T 18.10.2026 19:00: dipten +%65.1 (öncesinde 30g tepeden %-23.6, RVOL 0.58, OI 72s %-10.2, funding -0.0339)
- CFG 25.11.2026 01:00: dipten +%62.3 (öncesinde 30g tepeden %-61.3, RVOL 0.74, OI 72s %-9.5, funding -0.0047)
- BMT 15.10.2026 02:00: dipten +%57.1 (öncesinde 30g tepeden %-25.3, RVOL 0.99, OI 72s %-15.0, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- MOVR: dip 0.126, şimdi 0.111 (6 saat önce tetik), 30g düşüş %-86.4, RVOL 0.57 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: STRK, ONDO, BTC, MAGMA, HYPE, LIT, INJ, TAO, BNB, ETH, SOL, VVV, NEAR, INIT, PONS

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 6)

- Tümü: 429 dip, %24.2 başarılı dönüş, ort 0.078R
- Kurala uyanlar: 34 dip, %23.5 başarılı, ort -0.039R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 386 dip, %25.4, ort 0.104R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.