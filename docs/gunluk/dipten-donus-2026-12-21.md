# 🚀 Dipten Dönüş Raporu — 21.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 611 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %8.8'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.24 | 3.988 | +0.57 | +0.67 | ✓ |
| OI değişimi son 24s % | -7.865 | -3.395 | -0.46 | -0.20 | ✓ |
| 30 günlük tepeden düşüş % | -38.311 | -35.643 | -0.39 | -0.66 | ✓ |
| OI değişimi dipten önceki 72s % | -12.258 | -8.469 | -0.37 | -0.07 | ✗ |
| Global L/S | 1.073 | 1.188 | -0.33 | +0.05 | ✗ |
| Global L/S 24s değişim | -0.023 | -0.03 | +0.25 | +0.07 | ✗ |
| Dibe son 24s'te düşüş % | -8.826 | -8.919 | -0.21 | -0.50 | ✓ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.924 | 1.014 | -0.20 | +0.40 | ✗ |
| Agresif alım değişimi (24s - önceki 72s) | -0.007 | -0.009 | +0.18 | -0.24 | ✗ |
| Dip mumunun alt fitil oranı | 0.448 | 0.42 | +0.16 | -0.39 | ✗ |
| Son 24s hacim / önceki 7g ort. | 0.965 | 1.08 | -0.14 | +0.36 | ✗ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | +0.13 | +0.18 | ✓ |
| Top trader L/S | 2.21 | 2.033 | -0.13 | -0.08 | ✗ |
| RSI(14s) tetikte | 44.424 | 41.987 | +0.11 | +0.17 | ✓ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 190 işlem, kazanma %35.3, ort -0.119R, 3x ort ROE %-1.06, PF 0.88

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.246 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1 VE Dibe son 24s'te düşüş % ≤ -6.35 | 0.44 (34, %14.7) | 3 / %100.0 / 1.723 / None | %19.31 | %32.19 |
| Dip mumunun alt fitil oranı ≤ 0.246 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1 VE Dipten bu yana saat ≤ 3 | 0.374 (39, %12.8) | 2 / %100.0 / 1.475 / None | %17.48 | %29.14 |
| Son 24s hacim / önceki 7g ort. ≤ 0.785 VE Dibe son 24s'te düşüş % ≤ -6.35 VE Dip mumunun alt fitil oranı ≤ 0.422 | 0.391 (35, %11.4) | 20 / %20.0 / -0.525 / 0.34 | %-6.6 | %-11.0 |
| Son 24s hacim / önceki 7g ort. ≤ 0.785 VE Dibe son 24s'te düşüş % ≤ -6.35 | 0.222 (56, %14.3) | 41 / %17.1 / -0.617 / 0.26 | %-7.57 | %-12.62 |
| Son 24s hacim / önceki 7g ort. ≤ 0.785 VE Dip mumunun alt fitil oranı ≤ 0.315 | 0.196 (41, %7.3) | 13 / %23.1 / -0.505 / 0.32 | %-6.99 | %-11.64 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.246 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1 VE Dibe son 24s'te düşüş % ≤ -6.35 | 0.44 (34) | 3 / 1.723 / None |
| Son 24s hacim / önceki 7g ort. ≤ 0.785 VE Dibe son 24s'te düşüş % ≤ -6.35 VE Funding (son) ≥ -0.00501 | 0.391 (41) | 9 / -0.635 / 0.2 |
| Dip mumunun alt fitil oranı ≤ 0.246 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1 VE Dipten bu yana saat ≤ 3 | 0.374 (39) | 2 / 1.475 / None |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- WOO 05.12.2026 13:00: dipten +%150.9 (öncesinde 30g tepeden %-50.2, RVOL 2.37, OI 72s %-8.6, funding None)
- AVA 11.09.2026 01:00: dipten +%120.9 (öncesinde 30g tepeden %-32.1, RVOL 0.43, OI 72s %None, funding 0.005)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- RARE 13.11.2026 03:00: dipten +%88.9 (öncesinde 30g tepeden %-39.9, RVOL 1.62, OI 72s %0.3, funding 0.005)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- C 15.09.2026 18:00: dipten +%78.2 (öncesinde 30g tepeden %-29.1, RVOL 0.79, OI 72s %None, funding 0.0028)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- APE 05.12.2026 19:00: dipten +%71.3 (öncesinde 30g tepeden %-71.2, RVOL 0.93, OI 72s %-37.2, funding None)

## Şu an dipten dönen coinler (son 48 saat)

- ONDO: dip 0.1818, şimdi 0.186 (3 saat önce tetik), 30g düşüş %-42.3, RVOL 3.24 · 🔥 CoinGecko trend
- 0G: dip 0.0651, şimdi 0.0688 (6 saat önce tetik), 30g düşüş %-45.7, RVOL 3.07

CoinGecko'da şu an trend olanlar: STRK, GEN, BTC, ONDO, VVV, HYPE, SUI, SPX, SOL, FET, PI, PONS, AAVE, MON, AERO

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 8)

- Tümü: 411 dip, %23.4 başarılı dönüş, ort 0.038R
- Kurala uyanlar: 32 dip, %18.8 başarılı, ort -0.148R
- İnternette trend olan (CoinGecko): 38 dip, %13.2 başarılı, ort -0.188R · trend olmayan: 373 dip, %24.4, ort 0.061R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.