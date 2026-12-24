# 🚀 Dipten Dönüş Raporu — 24.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 649 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %11.7'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.396 | 4.004 | +0.76 | +0.58 | ✓ |
| 30 günlük tepeden düşüş % | -38.909 | -35.524 | -0.37 | -0.47 | ✓ |
| Dibe son 24s'te düşüş % | -11.177 | -9.11 | -0.33 | -0.52 | ✓ |
| OI değişimi son 24s % | -6.738 | -3.224 | -0.33 | -0.11 | ✓ |
| OI değişimi dipten önceki 72s % | -11.143 | -8.004 | -0.25 | +0.06 | ✗ |
| Global L/S 24s değişim | -0.07 | -0.029 | -0.25 | -0.20 | ✓ |
| Agresif alım değişimi (24s - önceki 72s) | -0.006 | -0.009 | +0.21 | -0.01 | ✗ |
| Top trader L/S | 2.241 | 2.278 | -0.17 | -0.10 | ✓ |
| BTC son 24s % | -0.153 | -0.522 | +0.15 | +0.27 | ✓ |
| RSI pozitif uyumsuzluk (dip daha alçak, RSI daha yüksek) | 1.0 | 0.0 | +0.15 | +0.26 | ✓ |
| Dip mumunun alt fitil oranı | 0.5 | 0.429 | +0.15 | -0.36 | ✗ |
| Dipten bu yana saat | 3.0 | 3.0 | -0.11 | +0.09 | ✗ |
| Funding (son) | 0.005 | 0.005 | +0.10 | +0.27 | ✓ |
| Global L/S | 1.27 | 1.347 | -0.08 | -0.00 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 198 işlem, kazanma %36.9, ort -0.087R, 3x ort ROE %-0.84, PF 0.9

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| 30 günlük tepeden düşüş % ≤ -44.9 VE Stop mesafesi % ≥ 4.04 VE Son 24s hacim / önceki 7g ort. ≥ 0.761 | 0.574 (39, %23.1) | 88 / %43.2 / 0.113 / 1.25 | %2.18 | %3.63 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Stop mesafesi % ≥ 4.04 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0258 | 0.573 (39, %23.1) | 91 / %39.6 / -0.026 / 1.01 | %0.05 | %0.08 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Dipten bu yana saat ≤ 2 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.19 | 0.545 (43, %18.6) | 39 / %28.2 / -0.335 / 0.63 | %-3.76 | %-6.26 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Stop mesafesi % ≥ 4.04 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.19 | 0.53 (38, %23.7) | 40 / %30.0 / -0.321 / 0.64 | %-3.69 | %-6.15 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Likidite avı (7g dibin altına fitil, üstünde kapanış) ≥ 1 VE Dibe son 24s'te düşüş % ≥ -12.7 | 0.544 (36, %19.4) | 20 / %35.0 / -0.08 / 1.02 | %0.14 | %0.23 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| 30 günlük tepeden düşüş % ≤ -44.9 VE Dipten bu yana saat ≤ 2 VE Funding (son) ≥ -0.00549 | 0.654 (41) | 11 / -0.272 / 0.96 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Stop mesafesi % ≥ 4.04 VE Son 24s hacim / önceki 7g ort. ≥ 0.761 | 0.574 (39) | 88 / 0.113 / 1.25 |
| 30 günlük tepeden düşüş % ≤ -44.9 VE Stop mesafesi % ≥ 4.04 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0258 | 0.573 (39) | 91 / -0.026 / 1.01 |

Karar: ✅ kural TEST dönemini geçti, kâğıt hesapta uygulanıyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- BMT 18.10.2026 20:00: dipten +%216.5 (öncesinde 30g tepeden %-29.2, RVOL 0.76, OI 72s %-8.8, funding 0.005)
- MEME 29.11.2026 10:00: dipten +%168.7 (öncesinde 30g tepeden %-40.3, RVOL 0.9, OI 72s %-11.1, funding 0.0018)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- PORTAL 03.12.2026 09:00: dipten +%81.4 (öncesinde 30g tepeden %-50.9, RVOL 1.99, OI 72s %197.3, funding None)
- CYBER 05.11.2026 15:00: dipten +%79.5 (öncesinde 30g tepeden %-45.3, RVOL 0.68, OI 72s %-11.7, funding 0.005)
- C 15.09.2026 18:00: dipten +%78.2 (öncesinde 30g tepeden %-29.1, RVOL 0.79, OI 72s %None, funding 0.0028)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- MANTRA 14.12.2026 05:00: dipten +%61.9 (öncesinde 30g tepeden %-73.3, RVOL 3.58, OI 72s %32.9, funding None)

## Şu an dipten dönen coinler (son 48 saat)

- MOVR: dip 0.126, şimdi 0.111 (6 saat önce tetik), 30g düşüş %-86.4, RVOL 0.57 · ✅ kurala uyuyor
- CHZ: dip 0.00611, şimdi 0.0064 (11 saat önce tetik), 30g düşüş %-34.7, RVOL 4.33
- FET: dip 0.0768, şimdi 0.0807 (13 saat önce tetik), 30g düşüş %-41.6, RVOL 0.71
- RVN: dip 0.000515, şimdi 0.000565 (33 saat önce tetik), 30g düşüş %-47.1, RVOL 0.39 · ✅ kurala uyuyor
- POL: dip 0.05326, şimdi 0.0567 (33 saat önce tetik), 30g düşüş %-33.8, RVOL 0.97 · 🔥 CoinGecko trend
- CYBER: dip 0.145, şimdi 0.164 (33 saat önce tetik), 30g düşüş %-44.2, RVOL 0.9
- ZEC: dip 588.3, şimdi 724 (34 saat önce tetik), 30g düşüş %-40.2, RVOL 1.42 · 🔥 CoinGecko trend
- NEAR: dip 2.078, şimdi 2.223 (43 saat önce tetik), 30g düşüş %-41.6, RVOL 0.67

CoinGecko'da şu an trend olanlar: BTC, SOL, HYPE, ONDO, PONS, LIT, ETH, SUI, ZEC, SOMI, VVV, STRK, SKY, INJ, POL

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 10)

- Tümü: 425 dip, %23.5 başarılı dönüş, ort 0.058R
- Kurala uyanlar: 33 dip, %21.2 başarılı, ort -0.108R
- İnternette trend olan (CoinGecko): 43 dip, %14.0 başarılı, ort -0.158R · trend olmayan: 382 dip, %24.6, ort 0.082R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.