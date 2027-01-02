# 🚀 Dipten Dönüş Raporu — 02.01.2027

120 coin, son 120 gün, 1 saatlik mumlar. 492 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %5.7'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 08.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.347 | 4.008 | +0.96 | +0.31 | ✓ |
| Dibe son 24s'te düşüş % | -12.66 | -9.106 | -0.95 | -0.38 | ✓ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.99 | 0.907 | +0.79 | +0.32 | ✓ |
| 30 günlük tepeden düşüş % | -39.385 | -32.828 | -0.62 | -0.49 | ✓ |
| Son 24s hacim / önceki 7g ort. | 1.06 | 1.022 | +0.50 | +0.03 | ✗ |
| OI değişimi son 24s % | -3.214 | -3.652 | -0.44 | -0.88 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.005 | -0.012 | +0.38 | -0.14 | ✗ |
| BTC son 7g % | -2.746 | -2.237 | -0.38 | None | ✗ |
| Global L/S 24s değişim | -0.07 | -0.033 | -0.31 | +0.72 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 1.008 | 0.987 | +0.27 | +0.10 | ✓ |
| Global L/S | 1.28 | 1.354 | -0.24 | +0.80 | ✗ |
| Funding (son) | 0.005 | 0.005 | -0.21 | +0.24 | ✗ |
| RSI(14s) tetikte | 37.379 | 41.509 | -0.20 | -0.40 | ✓ |
| Son 24s agresif alım oranı | 0.483 | 0.474 | +0.14 | -0.32 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 148 işlem, kazanma %30.4, ort -0.376R, 3x ort ROE %-4.79, PF 0.48

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| BTC son 7g % ≤ -3.61 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.03 VE Dibe son 24s'te düşüş % ≤ -10.8 | 0.684 (30, %13.3) | 0 / %None / None / None | %None | %None |
| BTC son 7g % ≤ -3.61 VE Son 24s hacim / önceki 7g ort. ≥ 1.45 VE Dibe son 24s'te düşüş % ≤ -10.8 | 0.705 (28, %14.3) | 0 / %None / None / None | %None | %None |
| BTC son 7g % ≤ -2.24 VE 30 günlük tepeden düşüş % ≤ -41.8 | 0.584 (32, %28.1) | 0 / %None / None / None | %None | %None |
| BTC son 7g % ≤ -3.61 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 1.03 | 0.527 (39, %10.3) | 0 / %None / None / None | %None | %None |
| BTC son 7g % ≤ -3.61 VE Son 24s hacim / önceki 7g ort. ≥ 1.45 | 0.53 (36, %11.1) | 0 / %None / None / None | %None | %None |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| BTC son 7g % ≤ -2.24 VE OI değişimi dipten önceki 72s % ≤ -12.4 VE Top trader L/S ≥ 1.99 | 0.811 (40) | 0 / None / None |
| BTC son 7g % ≤ -2.24 VE OI değişimi dipten önceki 72s % ≤ -12.4 VE Dip mumunun alt fitil oranı ≥ 0.399 | 0.873 (29) | 0 / None / None |
| BTC son 7g % ≤ -2.24 VE OI değişimi dipten önceki 72s % ≤ -14.6 VE OI değişimi son 24s % ≤ 0.746 | 0.858 (30) | 0 / None / None |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- HUMA 14.11.2026 21:00: dipten +%70.7 (öncesinde 30g tepeden %-80.2, RVOL 0.73, OI 72s %-14.0, funding -0.0302)
- CETUS 15.09.2026 18:00: dipten +%51.2 (öncesinde 30g tepeden %-34.3, RVOL 1.21, OI 72s %None, funding 0.005)
- BB 16.09.2026 17:00: dipten +%46.4 (öncesinde 30g tepeden %-47.2, RVOL 0.88, OI 72s %None, funding 0.005)
- ZKP 14.11.2026 21:00: dipten +%44.4 (öncesinde 30g tepeden %-39.7, RVOL 1.85, OI 72s %-17.6, funding 0.005)
- MMT 16.09.2026 17:00: dipten +%44.3 (öncesinde 30g tepeden %-38.0, RVOL 2.15, OI 72s %None, funding -0.0031)
- BANK 26.10.2026 03:00: dipten +%44.2 (öncesinde 30g tepeden %-33.4, RVOL 1.03, OI 72s %-14.1, funding 0.005)
- CVC 30.10.2026 03:00: dipten +%41.1 (öncesinde 30g tepeden %-42.6, RVOL 1.53, OI 72s %1.6, funding 0.005)
- HUMA 12.11.2026 07:00: dipten +%41.1 (öncesinde 30g tepeden %-79.3, RVOL 1.19, OI 72s %-23.8, funding -0.032)
- BANK 23.10.2026 22:00: dipten +%40.1 (öncesinde 30g tepeden %-32.8, RVOL 1.36, OI 72s %-13.9, funding 0.005)
- TLM 14.11.2026 21:00: dipten +%38.6 (öncesinde 30g tepeden %-39.1, RVOL 1.62, OI 72s %-12.1, funding 0.005)
- HUMA 26.10.2026 02:00: dipten +%37.3 (öncesinde 30g tepeden %-40.2, RVOL 1.1, OI 72s %-17.4, funding 0.005)
- RUNE 02.11.2026 04:00: dipten +%37.2 (öncesinde 30g tepeden %-40.5, RVOL 2.0, OI 72s %-16.8, funding 0.01)

## Şu an dipten dönen coinler (son 48 saat)

- MANTRA: dip 0.00105, şimdi 0.00107 (3 saat önce tetik), 30g düşüş %-50.7, RVOL 3.43 · ✅ kurala uyuyor
- RESOLV: dip 0.00631, şimdi 0.00661 (27 saat önce tetik), 30g düşüş %-60.9, RVOL 0.7
- FF: dip 0.02193, şimdi 0.02166 (31 saat önce tetik), 30g düşüş %-77.0, RVOL 0.99
- RVN: dip 0.000446, şimdi 0.000439 (31 saat önce tetik), 30g düşüş %-46.8, RVOL 0.48
- AVNT: dip 0.0391, şimdi 0.0489 (34 saat önce tetik), 30g düşüş %-36.6, RVOL 4.04 · 🔥 CoinGecko trend

CoinGecko'da şu an trend olanlar: MAGMA, ZEC, BTC, PI, TAO, STRK, SOL, SKYAI, AVNT, ETH, QNT, PONS, VVV, XRP, BDX

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 7)

- Tümü: 444 dip, %24.1 başarılı dönüş, ort 0.071R
- Kurala uyanlar: 38 dip, %21.1 başarılı, ort -0.142R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 401 dip, %25.2, ort 0.096R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.