# 🚀 Dipten Dönüş Raporu — 29.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 621 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %11.6'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.295 | 4.06 | +0.68 | +0.71 | ✓ |
| Dibe son 24s'te düşüş % | -11.495 | -9.576 | -0.44 | -0.60 | ✓ |
| 30 günlük tepeden düşüş % | -40.458 | -34.584 | -0.44 | -0.49 | ✓ |
| Global L/S | 1.035 | 1.286 | -0.39 | -0.15 | ✓ |
| OI değişimi dipten önceki 72s % | -11.143 | -8.865 | -0.32 | +0.10 | ✗ |
| OI değişimi son 24s % | -5.819 | -3.625 | -0.31 | -0.12 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.005 | -0.008 | +0.28 | -0.10 | ✗ |
| Global L/S 24s değişim | -0.085 | -0.033 | -0.28 | -0.27 | ✓ |
| RSI(14s) tetikte | 40.159 | 41.678 | -0.15 | +0.17 | ✗ |
| Dipten bu yana saat | 3.0 | 3.0 | -0.15 | +0.19 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.15 | +0.14 | ✓ |
| BTC son 7g % | -2.67 | -2.138 | -0.14 | -0.23 | ✓ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.987 | 1.025 | -0.13 | +0.70 | ✗ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.831 | 0.936 | -0.12 | +0.09 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 203 işlem, kazanma %34.5, ort -0.125R, 3x ort ROE %-1.39, PF 0.84

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| 30 günlük tepeden düşüş % ≤ -44.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Dipten bu yana saat ≤ 2 | 0.595 (36, %22.2) | 50 / %24.0 / -0.452 / 0.57 | %-4.61 | %-7.69 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.826 VE 30 günlük tepeden düşüş % ≤ -34.7 VE Son 24s agresif alım oranı ≤ 0.494 | 0.528 (36, %19.4) | 32 / %18.8 / -0.46 / 0.47 | %-6.03 | %-10.06 |
| 30 günlük tepeden düşüş % ≤ -44.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.72 | 0.543 (34, %23.5) | 73 / %28.8 / -0.27 / 0.74 | %-2.52 | %-4.21 |
| Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.826 VE 30 günlük tepeden düşüş % ≤ -34.7 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.07 | 0.509 (38, %18.4) | 30 / %13.3 / -0.639 / 0.31 | %-8.36 | %-13.94 |
| 30 günlük tepeden düşüş % ≤ -44.8 VE Dipten bu yana saat ≤ 2 VE Stop mesafesi % ≥ 4.08 | 0.54 (33, %27.3) | 63 / %22.2 / -0.488 / 0.47 | %-6.35 | %-10.58 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| 30 günlük tepeden düşüş % ≤ -44.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Funding (son) ≥ -0.00569 | 0.681 (33) | 10 / 0.155 / 1.66 |
| 30 günlük tepeden düşüş % ≤ -44.8 VE Dipten bu yana saat ≤ 2 VE Funding (son) ≥ -0.00569 | 0.56 (42) | 10 / 0.155 / 1.66 |
| 30 günlük tepeden düşüş % ≤ -44.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 0 VE Dipten bu yana saat ≤ 2 | 0.595 (36) | 50 / -0.452 / 0.57 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- HUMA 14.11.2026 21:00: dipten +%70.7 (öncesinde 30g tepeden %-80.2, RVOL 0.73, OI 72s %-14.0, funding -0.0302)
- THE 20.11.2026 19:00: dipten +%69.0 (öncesinde 30g tepeden %-57.1, RVOL 1.82, OI 72s %-8.2, funding 0.0198)
- CFG 25.11.2026 01:00: dipten +%62.3 (öncesinde 30g tepeden %-61.3, RVOL 0.74, OI 72s %-9.5, funding -0.0047)
- SENT 30.10.2026 06:00: dipten +%59.0 (öncesinde 30g tepeden %-35.7, RVOL 1.31, OI 72s %-14.2, funding 0.005)
- BIGTIME 22.12.2026 06:00: dipten +%58.9 (öncesinde 30g tepeden %-51.7, RVOL 1.08, OI 72s %-2.4, funding None)
- MARSCOIN 01.12.2026 00:00: dipten +%56.4 (öncesinde 30g tepeden %-76.2, RVOL 0.96, OI 72s %-35.0, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- FF: dip 0.02985, şimdi 0.03047 (5 saat önce tetik), 30g düşüş %-69.6, RVOL 2.68 · ✅ kurala uyuyor
- FET: dip 0.0728, şimdi 0.0758 (18 saat önce tetik), 30g düşüş %-42.4, RVOL 1.02
- ZRO: dip 0.54, şimdi 0.55 (19 saat önce tetik), 30g düşüş %-54.1, RVOL 2.87 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: VVV, BTC, ONDO, MAGMA, ICNT, ZEC, JUP, PUMP, XRP, PI, ETH, SPX, HOME, FRAX, SKYAI

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 6)

- Tümü: 432 dip, %24.1 başarılı dönüş, ort 0.074R
- Kurala uyanlar: 35 dip, %22.9 başarılı, ort -0.067R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 389 dip, %25.2, ort 0.1R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.