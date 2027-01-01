# 🚀 Dipten Dönüş Raporu — 01.01.2027

120 coin, son 120 gün, 1 saatlik mumlar. 426 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %5.4'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 09.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Dibe son 24s'te düşüş % | -12.271 | -9.035 | -0.89 | -0.74 | ✓ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.885 | 0.897 | +0.72 | -0.22 | ✗ |
| Stop mesafesi % | 4.318 | 4.008 | +0.70 | +0.12 | ✓ |
| 30 günlük tepeden düşüş % | -37.954 | -32.351 | -0.55 | +0.02 | ✗ |
| Funding (son) | 0.005 | 0.005 | -0.51 | +0.20 | ✗ |
| BTC son 7g % | -2.67 | -2.237 | -0.38 | None | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.34 | -0.95 | ✓ |
| Dip mumunun alt fitil oranı | 0.389 | 0.403 | -0.30 | +0.82 | ✗ |
| Son 24s agresif alım oranı | 0.47 | 0.475 | -0.30 | -0.69 | ✓ |
| Top trader L/S | 2.103 | 2.169 | -0.28 | +0.29 | ✗ |
| Son 24s hacim / önceki 7g ort. | 1.03 | 1.032 | +0.27 | +0.34 | ✓ |
| OI değişimi son 24s % | -6.183 | -3.639 | -0.26 | -0.87 | ✓ |
| Global L/S | 1.27 | 1.31 | -0.24 | +1.11 | ✗ |
| RSI(14s) tetikte | 37.771 | 42.06 | -0.21 | -0.95 | ✓ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 130 işlem, kazanma %27.7, ort -0.467R, 3x ort ROE %-6.01, PF 0.37

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| BTC son 7g % ≤ -2.6 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.01 VE Dip mumunun alt fitil oranı ≤ 0.621 | 0.784 (29, %20.7) | 0 / %None / None / None | %None | %None |
| RSI(14s) tetikte ≤ 32.7 VE Dip mumunun alt fitil oranı ≥ 0.293 VE Son 24s agresif alım oranı ≤ 0.492 | 0.778 (29, %10.3) | 20 / %35.0 / -0.185 / 0.73 | %-2.43 | %-4.06 |
| BTC son 7g % ≤ -2.6 VE 30 günlük tepeden düşüş % ≤ -32.7 VE Dip mumunun alt fitil oranı ≥ 0.293 | 0.814 (26, %19.2) | 0 / %None / None / None | %None | %None |
| BTC son 7g % ≤ -2.6 VE 30 günlük tepeden düşüş % ≤ -32.7 VE Stop mesafesi % ≤ 4.57 | 0.812 (26, %15.4) | 0 / %None / None / None | %None | %None |
| RSI(14s) tetikte ≤ 32.7 VE Dip mumunun alt fitil oranı ≥ 0.293 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.687 | 0.78 (28, %10.7) | 24 / %29.2 / -0.325 / 0.56 | %-4.31 | %-7.18 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| OI değişimi dipten önceki 72s % ≤ -12.3 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.01 VE Son 24s hacim / önceki 7g ort. ≥ 0.894 | 0.923 (33) | 19 / -0.219 / 0.63 |
| OI değişimi dipten önceki 72s % ≤ -12.3 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.01 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≥ 0.897 | 0.923 (33) | 18 / -0.272 / 0.58 |
| OI değişimi dipten önceki 72s % ≤ -12.3 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.01 VE BTC son 7g % ≤ -2.24 | 1.048 (25) | 0 / None / None |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- CETUS 15.09.2026 18:00: dipten +%51.2 (öncesinde 30g tepeden %-34.3, RVOL 1.21, OI 72s %None, funding 0.005)
- ZKC 14.11.2026 21:00: dipten +%49.4 (öncesinde 30g tepeden %-42.7, RVOL 1.66, OI 72s %-9.8, funding -0.0016)
- TST 08.11.2026 21:00: dipten +%46.6 (öncesinde 30g tepeden %-41.4, RVOL 1.04, OI 72s %-7.8, funding 0.005)
- ZKP 14.11.2026 21:00: dipten +%44.4 (öncesinde 30g tepeden %-39.7, RVOL 1.85, OI 72s %-17.6, funding 0.005)
- MMT 16.09.2026 17:00: dipten +%44.3 (öncesinde 30g tepeden %-38.0, RVOL 2.15, OI 72s %None, funding -0.0031)
- BANK 26.10.2026 03:00: dipten +%44.2 (öncesinde 30g tepeden %-33.4, RVOL 1.03, OI 72s %-14.1, funding 0.005)
- BANK 23.10.2026 22:00: dipten +%40.1 (öncesinde 30g tepeden %-32.8, RVOL 1.36, OI 72s %-13.9, funding 0.005)
- HEI 25.11.2026 14:00: dipten +%38.1 (öncesinde 30g tepeden %-37.6, RVOL 0.58, OI 72s %-7.7, funding 0.005)
- TST 05.11.2026 15:00: dipten +%37.2 (öncesinde 30g tepeden %-37.8, RVOL 1.15, OI 72s %-10.9, funding 0.0141)
- RUNE 02.11.2026 04:00: dipten +%37.2 (öncesinde 30g tepeden %-40.5, RVOL 2.0, OI 72s %-16.8, funding 0.01)
- HEI 14.11.2026 22:00: dipten +%36.9 (öncesinde 30g tepeden %-42.7, RVOL 1.69, OI 72s %-14.6, funding -0.0077)

## Şu an dipten dönen coinler (son 48 saat)

- FF: dip 0.02193, şimdi 0.02409 (8 saat önce tetik), 30g düşüş %-77.0, RVOL 0.99
- AVNT: dip 0.0391, şimdi 0.043 (11 saat önce tetik), 30g düşüş %-36.6, RVOL 4.04
- LUNC: dip 3.235e-05, şimdi 3.348e-05 (13 saat önce tetik), 30g düşüş %-29.7, RVOL 2.82 · ✅ kurala uyuyor
- THETA: dip 0.0967, şimdi 0.0962 (17 saat önce tetik), 30g düşüş %-29.1, RVOL 3.32
- FET: dip 0.0702, şimdi 0.0724 (31 saat önce tetik), 30g düşüş %-44.1, RVOL 1.57
- ONDO: dip 0.138, şimdi 0.1388 (35 saat önce tetik), 30g düşüş %-52.4, RVOL 0.96

CoinGecko'da şu an trend olanlar: BTC, NEAR, STRK, MAGMA, TAO, PI, PEARL, ZAMA, ZRO, STONK, PEAQ, SOL, VVV, APT, SKYAI

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 9)

- Tümü: 439 dip, %24.1 başarılı dönüş, ort 0.076R
- Kurala uyanlar: 37 dip, %21.6 başarılı, ort -0.118R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 396 dip, %25.3, ort 0.102R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.