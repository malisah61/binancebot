# 🚀 Dipten Dönüş Raporu — 19.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 581 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %8.4'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.167 | 4.008 | +0.77 | +0.95 | ✓ |
| Dibe son 24s'te düşüş % | -13.345 | -9.317 | -0.54 | -1.04 | ✓ |
| 30 günlük tepeden düşüş % | -38.927 | -35.241 | -0.53 | -0.53 | ✓ |
| Global L/S 24s değişim | -0.054 | -0.033 | +0.40 | -0.47 | ✗ |
| OI değişimi dipten önceki 72s % | -12.527 | -9.501 | -0.37 | -0.18 | ✓ |
| Likidite avı (7g dibin altına fitil, üstünde kapanış) | 0.0 | 0.0 | -0.26 | +0.22 | ✗ |
| RSI(14s) tetikte | 39.316 | 41.274 | -0.21 | -0.14 | ✓ |
| Global L/S | 1.083 | 1.19 | -0.20 | +0.01 | ✗ |
| Top trader L/S | 1.86 | 1.975 | -0.18 | -0.09 | ✗ |
| Son 24s agresif alım oranı | 0.482 | 0.479 | -0.18 | -0.09 | ✗ |
| Funding (son) | 0.005 | 0.002 | +0.15 | None | ✗ |
| Son 24s hacim / önceki 7g ort. | 0.986 | 1.043 | +0.13 | +0.57 | ✓ |
| OI değişimi son 24s % | -7.984 | -3.998 | -0.12 | -0.38 | ✓ |
| BTC son 7g % | -2.731 | -2.237 | -0.11 | -0.95 | ✓ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 184 işlem, kazanma %33.7, ort -0.159R, 3x ort ROE %-1.84, PF 0.79

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.326 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.913 VE Dipten bu yana saat ≤ 4 | 0.399 (43, %4.7) | 10 / %50.0 / 0.451 / 2.01 | %6.87 | %11.45 |
| Dip mumunun alt fitil oranı ≤ 0.247 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.04 VE Agresif alım değişimi (24s - önceki 72s) ≥ -0.0244 | 0.37 (38, %5.3) | 5 / %100.0 / 1.626 / None | %19.47 | %32.45 |
| Dip mumunun alt fitil oranı ≤ 0.247 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.04 VE Dibe son 24s'te düşüş % ≥ -11.4 | 0.37 (38, %2.6) | 0 / %None / None / None | %None | %None |
| Dip mumunun alt fitil oranı ≤ 0.247 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.04 VE Agresif alım değişimi (24s - önceki 72s) ≤ 0.00943 | 0.374 (32, %9.4) | 2 / %100.0 / 1.48 / None | %20.21 | %33.69 |
| Dip mumunun alt fitil oranı ≤ 0.247 VE Stop mesafesi % ≤ 4.01 VE Hacim eğilimi (son 3g / önceki 7g) ≤ 1.29 | 0.376 (31, %6.5) | 4 / %25.0 / -0.215 / 0.75 | %-2.12 | %-3.53 |

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.247 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.04 VE OI değişimi dipten önceki 72s % ≥ -12.6 | 0.52 (33) | 1 / 2.225 / None |
| Dip mumunun alt fitil oranı ≤ 0.326 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 0.913 VE Dipten bu yana saat ≤ 4 | 0.399 (43) | 10 / 0.451 / 2.01 |
| Dip mumunun alt fitil oranı ≤ 0.247 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.04 VE OI değişimi son 24s % ≥ -6.62 | 0.432 (35) | 4 / 1.851 / None |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- SHELL 13.11.2026 03:00: dipten +%172.5 (öncesinde 30g tepeden %-34.9, RVOL 1.36, OI 72s %-4.9, funding 0.005)
- SHELL 08.11.2026 21:00: dipten +%165.9 (öncesinde 30g tepeden %-33.2, RVOL 0.69, OI 72s %-0.9, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)
- APE 05.12.2026 19:00: dipten +%71.3 (öncesinde 30g tepeden %-71.2, RVOL 0.93, OI 72s %-37.2, funding None)
- SENT 30.10.2026 06:00: dipten +%59.0 (öncesinde 30g tepeden %-35.7, RVOL 1.31, OI 72s %-14.2, funding 0.005)
- MARSCOIN 01.12.2026 00:00: dipten +%56.4 (öncesinde 30g tepeden %-76.2, RVOL 0.96, OI 72s %-35.0, funding 0.005)

## Şu an dipten dönen coinler (son 48 saat)

- SOXSB: dip 32.1, şimdi 32.8 (31 saat önce tetik), 30g düşüş %-62.2, RVOL 2.29 · ✅ kurala uyuyor

CoinGecko'da şu an trend olanlar: BTC, GALA, RIVER, STRK, JUP, PONS, AERO, INIT, MON, ZEC, NEAR, VIRTUAL, BABYDOGE, ANTS, PEPE

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 10)

- Tümü: 407 dip, %22.9 başarılı dönüş, ort 0.024R
- Kurala uyanlar: 32 dip, %18.8 başarılı, ort -0.148R
- İnternette trend olan (CoinGecko): 37 dip, %13.5 başarılı, ort -0.213R · trend olmayan: 370 dip, %23.8, ort 0.048R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.