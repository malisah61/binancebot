# 🚀 Dipten Dönüş Raporu — 18.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 639 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %9.1'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.346 | 4.053 | +0.78 | +0.94 | ✓ |
| 30 günlük tepeden düşüş % | -40.578 | -35.618 | -0.53 | -0.39 | ✓ |
| Dibe son 24s'te düşüş % | -13.345 | -9.671 | -0.52 | -1.11 | ✓ |
| OI değişimi dipten önceki 72s % | -13.289 | -8.629 | -0.44 | -0.10 | ✓ |
| Top trader L/S | 2.088 | 2.068 | -0.26 | -0.01 | ✗ |
| RSI(14s) tetikte | 38.965 | 41.118 | -0.24 | -0.15 | ✓ |
| Global L/S | 1.1 | 1.197 | -0.22 | +0.13 | ✗ |
| OI değişimi son 24s % | -7.767 | -4.07 | -0.18 | -0.43 | ✓ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | -0.18 | +0.18 | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.18 | +0.14 | ✗ |
| Funding (son) | 0.005 | 0.003 | +0.18 | None | ✗ |
| BTC son 7g % | -2.686 | -2.237 | -0.14 | -0.94 | ✓ |
| Dipten bu yana saat | 2.5 | 3.0 | -0.13 | -0.03 | ✗ |
| Global L/S 24s değişim | -0.059 | -0.03 | +0.10 | -0.39 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 194 işlem, kazanma %35.1, ort -0.168R, 3x ort ROE %-1.79, PF 0.79

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Dipten bu yana saat ≤ 4 | 0.486 (44, %6.8) | 12 / %50.0 / 0.352 / 1.79 | %5.4 | %8.99 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Son 24s agresif alım oranı ≤ 0.494 | 0.454 (45, %6.7) | 12 / %50.0 / 0.352 / 1.8 | %5.52 | %9.2 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.825 | 0.462 (38, %2.6) | 7 / %57.1 / 0.406 / 2.19 | %7.42 | %12.37 |
| Son 24s hacim / önceki 7g ort. ≤ 0.758 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.825 VE Dibe son 24s'te düşüş % ≤ -6.75 | 0.429 (40, %15.0) | 10 / %40.0 / -0.048 / 0.91 | %-0.64 | %-1.07 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Likidite avı (7g dibin altına fitil, üstünde kapanış) ≤ 0 | 0.43 (39, %7.7) | 9 / %44.4 / 0.254 / 1.73 | %5.24 | %8.74 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Dipten bu yana saat ≤ 4 | 0.486 (44) | 12 / 0.352 / 1.79 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.911 VE Dip mumunun alt fitil oranı ≤ 0.32 VE Son 24s agresif alım oranı ≤ 0.494 | 0.454 (45) | 12 / 0.352 / 1.8 |
| Son 24s hacim / önceki 7g ort. ≤ 0.758 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.825 VE Funding (son) ≥ -0.005 | 0.448 (41) | 0 / None / None |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- WOO 05.12.2026 13:00: dipten +%150.9 (öncesinde 30g tepeden %-50.2, RVOL 2.37, OI 72s %-8.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- LSK 25.10.2026 08:00: dipten +%98.2 (öncesinde 30g tepeden %-57.0, RVOL 1.4, OI 72s %-14.8, funding 0.0047)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- APE 05.12.2026 19:00: dipten +%71.3 (öncesinde 30g tepeden %-71.2, RVOL 0.93, OI 72s %-37.2, funding None)
- CFG 25.11.2026 01:00: dipten +%62.3 (öncesinde 30g tepeden %-61.3, RVOL 0.74, OI 72s %-9.5, funding -0.0047)

## Şu an dipten dönen coinler (son 48 saat)

- SOXSB: dip 32.1, şimdi 35.42 (7 saat önce tetik), 30g düşüş %-62.2, RVOL 2.29
- STX: dip 0.1656, şimdi 0.1823 (27 saat önce tetik), 30g düşüş %-41.4, RVOL 1.95
- ZAMA: dip 0.02992, şimdi 0.03248 (27 saat önce tetik), 30g düşüş %-53.3, RVOL 0.84
- PLUME: dip 0.00729, şimdi 0.00803 (29 saat önce tetik), 30g düşüş %-40.5, RVOL 2.03
- DASH: dip 25.47, şimdi 27.96 (30 saat önce tetik), 30g düşüş %-34.6, RVOL 1.4
- RENDER: dip 0.945, şimdi 1.04 (33 saat önce tetik), 30g düşüş %-36.8, RVOL 1.06
- ICP: dip 1.311, şimdi 1.46 (34 saat önce tetik), 30g düşüş %-48.9, RVOL 1.48
- LUMIA: dip 0.0324, şimdi 0.0343 (34 saat önce tetik), 30g düşüş %-58.6, RVOL 2.62

CoinGecko'da şu an trend olanlar: BTC, ENA, PI, HYPE, ETH, TAO, ZEC, LIT, NOT, VVV, SOL, ALGO, QNT, ONDO, AKT

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 16)

- Tümü: 401 dip, %21.7 başarılı dönüş, ort -0.009R
- Kurala uyanlar: 31 dip, %16.1 başarılı, ort -0.225R
- İnternette trend olan (CoinGecko): 37 dip, %13.5 başarılı, ort -0.213R · trend olmayan: 364 dip, %22.5, ort 0.012R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.