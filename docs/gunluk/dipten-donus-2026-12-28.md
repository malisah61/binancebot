# 🚀 Dipten Dönüş Raporu — 28.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 646 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %11.5'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 29.11.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.267 | 4.056 | +0.89 | +0.87 | ✓ |
| Dibe son 24s'te düşüş % | -10.814 | -9.401 | -0.45 | -0.61 | ✓ |
| OI değişimi dipten önceki 72s % | -11.345 | -8.48 | -0.38 | +0.00 | ✗ |
| Global L/S 24s değişim | -0.086 | -0.029 | -0.34 | -0.27 | ✓ |
| 30 günlük tepeden düşüş % | -38.718 | -35.529 | -0.34 | -0.43 | ✓ |
| Global L/S | 1.06 | 1.32 | -0.33 | +0.00 | ✗ |
| BTC son 7g % | -2.708 | -2.138 | -0.32 | -0.30 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.003 | -0.009 | +0.31 | -0.11 | ✗ |
| OI değişimi son 24s % | -6.708 | -3.587 | -0.28 | -0.12 | ✓ |
| Dipten bu yana saat | 3.0 | 3.0 | -0.22 | +0.13 | ✗ |
| Dip mumunun alt fitil oranı | 0.503 | 0.419 | +0.14 | -0.29 | ✗ |
| Son 24s agresif alım oranı | 0.483 | 0.478 | +0.12 | -0.28 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.10 | +0.23 | ✓ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.99 | 1.024 | -0.07 | +0.73 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 198 işlem, kazanma %37.4, ort -0.082R, 3x ort ROE %-0.61, PF 0.93

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.321 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 | 0.658 (46, %6.5) | 9 / %33.3 / 0.061 / 1.26 | %2.39 | %3.99 |
| Dip mumunun alt fitil oranı ≤ 0.238 VE Dibe son 24s'te düşüş % ≥ -11.3 VE Dipten bu yana saat ≤ 4 | 0.604 (38, %7.9) | 1 / %100.0 / 2.223 / None | %24.86 | %41.44 |
| Dip mumunun alt fitil oranı ≤ 0.321 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dibe son 24s'te düşüş % ≤ -6.7 | 0.576 (41, %7.3) | 13 / %53.8 / 0.61 / 2.25 | %7.93 | %13.22 |
| Dip mumunun alt fitil oranı ≤ 0.321 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 | 0.378 (60, %5.0) | 13 / %53.8 / 0.61 / 2.25 | %7.93 | %13.22 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.321 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dipten bu yana saat ≤ 3 | 0.658 (46) | 9 / 0.061 / 1.26 |
| Dip mumunun alt fitil oranı ≤ 0.238 VE Dibe son 24s'te düşüş % ≥ -11.3 VE Dipten bu yana saat ≤ 4 | 0.604 (38) | 1 / 2.223 / None |
| Dip mumunun alt fitil oranı ≤ 0.321 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.914 VE Dibe son 24s'te düşüş % ≤ -6.7 | 0.576 (41) | 13 / 0.61 / 2.25 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- JOE 05.12.2026 13:00: dipten +%85.7 (öncesinde 30g tepeden %-52.0, RVOL 2.36, OI 72s %-20.6, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- C 15.09.2026 18:00: dipten +%78.2 (öncesinde 30g tepeden %-29.1, RVOL 0.79, OI 72s %None, funding 0.0028)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- THE 20.11.2026 19:00: dipten +%69.0 (öncesinde 30g tepeden %-57.1, RVOL 1.82, OI 72s %-8.2, funding 0.0198)
- CFG 25.11.2026 01:00: dipten +%62.3 (öncesinde 30g tepeden %-61.3, RVOL 0.74, OI 72s %-9.5, funding -0.0047)

## Şu an dipten dönen coinler (son 48 saat)

- MOVR: dip 0.126, şimdi 0.111 (6 saat önce tetik), 30g düşüş %-86.4, RVOL 0.57 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: BTC, VVV, AERO, XRP, STRK, HYPE, POL, LIT, UNI, GRAM, SUI, NEAR, KAS, TAO, PUMP

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 4)

- Tümü: 431 dip, %24.1 başarılı dönüş, ort 0.073R
- Kurala uyanlar: 35 dip, %22.9 başarılı, ort -0.067R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 388 dip, %25.3, ort 0.098R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.