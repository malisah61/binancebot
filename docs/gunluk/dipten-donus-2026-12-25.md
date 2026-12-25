# 🚀 Dipten Dönüş Raporu — 25.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 610 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %10.2'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.251 | 4.01 | +0.59 | +0.72 | ✓ |
| 30 günlük tepeden düşüş % | -38.909 | -35.484 | -0.44 | -0.26 | ✓ |
| Dibe son 24s'te düşüş % | -11.065 | -9.317 | -0.38 | -0.43 | ✓ |
| Top trader L/S | 2.392 | 2.174 | -0.26 | +0.04 | ✗ |
| Agresif alım değişimi (24s - önceki 72s) | -0.004 | -0.009 | +0.23 | -0.12 | ✗ |
| OI değişimi dipten önceki 72s % | -11.705 | -8.99 | -0.20 | +0.25 | ✗ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.813 | 0.915 | -0.17 | +0.11 | ✗ |
| Global L/S 24s değişim | -0.054 | -0.029 | +0.14 | -0.48 | ✗ |
| RSI(14s) tetikte | 41.678 | 41.619 | -0.14 | +0.33 | ✗ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.12 | +0.02 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.12 | None | ✗ |
| BTC son 7g % | -2.59 | -2.237 | -0.10 | -0.02 | ✗ |
| OI değişimi son 24s % | -6.035 | -3.556 | -0.08 | -0.09 | ✗ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | +0.07 | +0.15 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 191 işlem, kazanma %37.7, ort -0.082R, 3x ort ROE %-0.77, PF 0.91

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE Son 24s hacim / önceki 7g ort. ≤ 1.45 | 0.532 (39, %15.4) | 3 / %66.7 / 1.142 / 3.7 | %12.62 | %21.03 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.26 | 0.532 (39, %15.4) | 3 / %66.7 / 1.142 / 3.7 | %12.62 | %21.03 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 | 0.493 (40, %15.0) | 3 / %66.7 / 1.142 / 3.7 | %12.62 | %21.03 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≥ 0 | 0.493 (40, %15.0) | 3 / %66.7 / 1.142 / 3.7 | %12.62 | %21.03 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) ≤ 1 | 0.493 (40, %15.0) | 3 / %66.7 / 1.142 / 3.7 | %12.62 | %21.03 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE Top trader L/S ≤ 3.32 | 0.567 (35) | 3 / 1.142 / 3.7 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE Son 24s hacim / önceki 7g ort. ≤ 1.45 | 0.532 (39) | 3 / 1.142 / 3.7 |
| Dip mumunun alt fitil oranı ≤ 0.244 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 0.8 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.26 | 0.532 (39) | 3 / 1.142 / 3.7 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- BMT 18.10.2026 20:00: dipten +%216.5 (öncesinde 30g tepeden %-29.2, RVOL 0.76, OI 72s %-8.8, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- CYBER 05.11.2026 15:00: dipten +%79.5 (öncesinde 30g tepeden %-45.3, RVOL 0.68, OI 72s %-11.7, funding 0.005)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- SENT 30.10.2026 06:00: dipten +%59.0 (öncesinde 30g tepeden %-35.7, RVOL 1.31, OI 72s %-14.2, funding 0.005)
- BMT 15.10.2026 02:00: dipten +%57.1 (öncesinde 30g tepeden %-25.3, RVOL 0.99, OI 72s %-15.0, funding 0.005)
- MARSCOIN 01.12.2026 00:00: dipten +%56.4 (öncesinde 30g tepeden %-76.2, RVOL 0.96, OI 72s %-35.0, funding 0.005)
- CETUS 15.09.2026 18:00: dipten +%51.2 (öncesinde 30g tepeden %-34.3, RVOL 1.21, OI 72s %None, funding 0.005)
- TRUMP 01.12.2026 00:00: dipten +%51.1 (öncesinde 30g tepeden %-66.8, RVOL 1.44, OI 72s %-28.4, funding -0.0008)

## Şu an dipten dönen coinler (son 48 saat)

- FET: dip 0.0768, şimdi 0.082 (37 saat önce tetik), 30g düşüş %-41.6, RVOL 0.71

CoinGecko'da şu an trend olanlar: GALA, SOL, ONDO, VVV, BTC, LIT, XRP, PI, ZEC, JUP, ENA, ADA, APT, SKYAI, WKC

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 6)

- Tümü: 429 dip, %24.2 başarılı dönüş, ort 0.078R
- Kurala uyanlar: 34 dip, %23.5 başarılı, ort -0.039R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 386 dip, %25.4, ort 0.104R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.