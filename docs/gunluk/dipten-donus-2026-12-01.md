# 🚀 Dipten Dönüş Raporu — 01.12.2026

118 coin, son 120 gün, 1 saatlik mumlar. 362 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %11.0'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 24.10.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Dipten bu yana saat | 7.0 | 3.0 | +0.62 | -0.24 | ✗ |
| RSI(14s) tetikte | 50.216 | 44.453 | +0.47 | -0.32 | ✗ |
| BTC son 24s % | 0.145 | -0.332 | +0.47 | -0.11 | ✗ |
| Dip mumunun alt fitil oranı | 0.367 | 0.452 | -0.33 | +0.16 | ✗ |
| 30 günlük tepeden düşüş % | -29.508 | -30.188 | +0.32 | +0.12 | ✓ |
| Global L/S 24s değişim | -0.018 | -0.028 | +0.29 | -0.21 | ✗ |
| Hacim eğilimi (son 3g / önceki 7g) | 1.036 | 0.895 | +0.25 | +0.53 | ✓ |
| Top trader L/S | 1.94 | 2.286 | -0.24 | +0.02 | ✗ |
| OI değişimi son 24s % | -4.529 | -3.593 | +0.22 | -0.79 | ✗ |
| Dibe son 24s'te düşüş % | -6.756 | -8.822 | +0.16 | -1.16 | ✗ |
| Son 24s hacim / önceki 7g ort. | 1.098 | 1.037 | +0.16 | +0.86 | ✓ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 0.0 | 0.0 | -0.14 | +0.06 | ✗ |
| Agresif alım değişimi (24s - önceki 72s) | -0.009 | -0.011 | +0.12 | -0.47 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.997 | 0.966 | +0.10 | +0.34 | ✓ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 115 işlem, kazanma %33.9, ort -0.31R, 3x ort ROE %-3.26, PF 0.56

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.024 | 1.165 (31, %38.7) | 17 / %23.5 / -0.448 / 0.43 | %-4.76 | %-7.94 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.714 | 1.135 (29, %44.8) | 18 / %33.3 / -0.319 / 0.54 | %-3.4 | %-5.67 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.23 | 1.134 (28, %35.7) | 16 / %18.8 / -0.59 / 0.29 | %-6.27 | %-10.45 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 | 0.985 (37, %37.8) | 20 / %30.0 / -0.39 / 0.46 | %-4.13 | %-6.89 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Son 24s agresif alım oranı ≥ 0.459 | 1.052 (28, %35.7) | 19 / %26.3 / -0.449 / 0.41 | %-4.75 | %-7.92 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.024 | 1.165 (31) | 17 / -0.448 / 0.43 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Hacim eğilimi (son 3g / önceki 7g) ≥ 0.714 | 1.135 (29) | 18 / -0.319 / 0.54 |
| Dip mumunun alt fitil oranı ≤ 0.43 VE Stop mesafesi % ≤ 3.8 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.23 | 1.134 (28) | 16 / -0.59 / 0.29 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AVA 11.09.2026 01:00: dipten +%120.9 (öncesinde 30g tepeden %-32.1, RVOL 0.43, OI 72s %-13.1, funding 0.005)
- SOPH 26.10.2026 10:00: dipten +%81.9 (öncesinde 30g tepeden %-66.0, RVOL 0.51, OI 72s %-37.1, funding -0.164)
- SOPH 24.10.2026 03:00: dipten +%67.4 (öncesinde 30g tepeden %-63.1, RVOL 3.55, OI 72s %-14.2, funding -0.1713)
- ONG 12.08.2026 22:00: dipten +%60.4 (öncesinde 30g tepeden %-19.5, RVOL 1.26, OI 72s %None, funding 0.005)
- PENDLE 16.08.2026 21:00: dipten +%59.0 (öncesinde 30g tepeden %-25.7, RVOL 1.1, OI 72s %None, funding -0.0139)
- FET 17.08.2026 08:00: dipten +%55.1 (öncesinde 30g tepeden %-25.9, RVOL 1.56, OI 72s %None, funding -0.0051)
- REZ 18.10.2026 19:00: dipten +%55.1 (öncesinde 30g tepeden %-36.6, RVOL 0.93, OI 72s %-22.2, funding 0.005)
- ARB 16.08.2026 01:00: dipten +%52.1 (öncesinde 30g tepeden %-22.2, RVOL 0.68, OI 72s %None, funding 0.0074)
- BCH 14.08.2026 14:00: dipten +%52.1 (öncesinde 30g tepeden %-12.5, RVOL 1.57, OI 72s %None, funding -0.0551)
- OP 16.08.2026 21:00: dipten +%51.1 (öncesinde 30g tepeden %-17.6, RVOL 0.82, OI 72s %None, funding -0.0044)
- SUI 18.08.2026 02:00: dipten +%50.7 (öncesinde 30g tepeden %-18.7, RVOL 1.72, OI 72s %None, funding -0.0087)
- BERA 14.08.2026 15:00: dipten +%49.6 (öncesinde 30g tepeden %-30.3, RVOL 1.1, OI 72s %None, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- AT: dip 0.0469, şimdi 0.0484 (3 saat önce tetik), 30g düşüş %-63.9, RVOL 0.98
- ASTER: dip 0.4612, şimdi 0.478 (16 saat önce tetik), 30g düşüş %-35.5, RVOL 1.31
- ETHFI: dip 0.4059, şimdi 0.4599 (18 saat önce tetik), 30g düşüş %-38.1, RVOL 0.85 · ✅ kurala uyuyor
- ACT: dip 0.0067, şimdi 0.00693 (18 saat önce tetik), 30g düşüş %-48.4, RVOL 4.43
- PYTH: dip 0.04341, şimdi 0.0483 (18 saat önce tetik), 30g düşüş %-38.3, RVOL 1.08
- FF: dip 0.08192, şimdi 0.08388 (24 saat önce tetik), 30g düşüş %-23.3, RVOL 1.53
- BEAMX: dip 0.002907, şimdi 0.003351 (26 saat önce tetik), 30g düşüş %-54.4, RVOL 1.53
- MET: dip 0.1523, şimdi 0.1777 (32 saat önce tetik), 30g düşüş %-55.6, RVOL 2.87
- WLFI: dip 0.0129, şimdi 0.0154 (35 saat önce tetik), 30g düşüş %-75.3, RVOL 1.31 · 🔥 CoinGecko trend
- DOT: dip 0.614, şimdi 0.679 (37 saat önce tetik), 30g düşüş %-38.4, RVOL 1.33
- SOPH: dip 0.0008, şimdi 0.00089 (46 saat önce tetik), 30g düşüş %-69.3, RVOL 0.35
- ATOM: dip 1.127, şimdi 1.198 (47 saat önce tetik), 30g düşüş %-27.6, RVOL 0.78

CoinGecko'da şu an trend olanlar: ASENSE, WLFI, TRUMP, XTEN, PENGU, EVAA, BTC, PEARL, LIT, DRV, HYPE, MON, BTW, ZEC, SOL

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 31)

- Tümü: 241 dip, %20.3 başarılı dönüş, ort -0.184R
- Kurala uyanlar: 6 dip, %16.7 başarılı, ort -0.187R
- İnternette trend olan (CoinGecko): 23 dip, %13.0 başarılı, ort -0.524R · trend olmayan: 218 dip, %21.1, ort -0.148R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.