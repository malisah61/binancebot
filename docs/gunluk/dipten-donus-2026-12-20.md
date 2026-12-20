# 🚀 Dipten Dönüş Raporu — 20.12.2026

120 coin, son 120 gün, 1 saatlik mumlar. 568 dip tetiği (yeni 30g dip + dipten %3 dönüş); bunların %9.9'i 7 gün içinde dibin %20 üstüne çıktı (başarılı dönüş). Eğitim/TEST ayrımı 01.12.2026.

## Başarılı dönüşlerden önce ne oluyor? (başarısız diplerle kıyas, medyan)

| Öncü işaret | Başarılı | Başarısız | Etki (eğitim) | Etki (test) | Kalıcı |
|---|---|---|---|---|---|
| Stop mesafesi % | 4.213 | 4.009 | +0.91 | +0.79 | ✓ |
| 30 günlük tepeden düşüş % | -38.481 | -35.241 | -0.42 | -0.50 | ✓ |
| Dibe son 24s'te düşüş % | -11.336 | -9.407 | -0.41 | -0.81 | ✓ |
| Global L/S | 1.036 | 1.154 | -0.34 | +0.06 | ✗ |
| OI değişimi dipten önceki 72s % | -11.716 | -8.833 | -0.30 | -0.08 | ✗ |
| Oynaklık sıkışması (24s ATR / 7g ATR) | 0.966 | 1.042 | -0.17 | +0.57 | ✗ |
| Son 24s hacim / önceki 7g ort. | 0.962 | 1.062 | -0.14 | +0.45 | ✗ |
| Global L/S 24s değişim | -0.071 | -0.03 | +0.14 | -0.18 | ✗ |
| Hacim eğilimi (son 3g / önceki 7g) | 0.873 | 0.931 | -0.12 | +0.04 | ✗ |
| OI değişimi son 24s % | -6.826 | -3.851 | -0.09 | -0.30 | ✗ |
| Top trader L/S | 2.231 | 2.024 | +0.09 | -0.02 | ✗ |
| Son 24s agresif alım oranı | 0.482 | 0.479 | -0.07 | -0.02 | ✗ |
| BTC son 7g % | -2.545 | -2.237 | -0.07 | -0.65 | ✗ |
| BTC son 24s % | -0.724 | -1.007 | -0.04 | +0.11 | ✗ |

Etki: standart fark (+ = başarılı dönüşlerde daha yüksek). Kalıcı ✓: eğitim ve test döneminde aynı yönde ve belirgin.

## Strateji simülasyonu (tetikte gir, stop dibin altı, hedef 1,5R + 3R, en çok 7 gün)

Her dipte körlemesine giriş — TEST: 175 işlem, kazanma %34.3, ort -0.138R, 3x ort ROE %-1.63, PF 0.82

| Kural (yalnız canlı verilebilen işaretler) | Eğitim ort R (n, başarılı %) | TEST n / kazanma / ort R / PF | 3x ort ROE | 5x ort ROE |
|---|---|---|---|---|

Futures verisi (OI, funding, L/S) de dahil edilince:

| Kural | Eğitim ort R (n) | TEST n / ort R / PF |
|---|---|---|
| Dip mumunun alt fitil oranı ≤ 0.238 VE OI değişimi dipten önceki 72s % ≤ -9 VE Oynaklık sıkışması (24s ATR / 7g ATR) ≤ 1.28 | 0.558 (31) | 6 / 0.35 / 1.43 |
| Dip mumunun alt fitil oranı ≤ 0.238 VE Son 24s hacim / önceki 7g ort. ≤ 1.26 VE OI değişimi dipten önceki 72s % ≥ -12.3 | 0.517 (36) | 0 / None / None |
| Dip mumunun alt fitil oranı ≤ 0.238 VE Son 24s hacim / önceki 7g ort. ≤ 1.26 VE OI değişimi son 24s % ≥ -9.56 | 0.471 (42) | 3 / 0.06 / 0.9 |

Karar: ❌ hiçbir kural TEST dönemini yeterince geçemedi; kâğıt hesapta ileri test olarak izleniyor

## Son 120 günün en büyük dipten dönüşleri

- AT 05.12.2026 13:00: dipten +%349.1 (öncesinde 30g tepeden %-75.9, RVOL 0.83, OI 72s %-39.0, funding None)
- SHELL 13.11.2026 03:00: dipten +%172.5 (öncesinde 30g tepeden %-34.9, RVOL 1.36, OI 72s %-4.9, funding 0.005)
- SHELL 08.11.2026 21:00: dipten +%165.9 (öncesinde 30g tepeden %-33.2, RVOL 0.69, OI 72s %-0.9, funding 0.005)
- STRK 01.12.2026 14:00: dipten +%161.7 (öncesinde 30g tepeden %-78.0, RVOL 0.69, OI 72s %-53.6, funding None)
- WOO 05.12.2026 13:00: dipten +%150.9 (öncesinde 30g tepeden %-50.2, RVOL 2.37, OI 72s %-8.6, funding None)
- AVA 11.09.2026 01:00: dipten +%120.9 (öncesinde 30g tepeden %-32.1, RVOL 0.43, OI 72s %None, funding 0.005)
- ALLO 05.12.2026 16:00: dipten +%120.4 (öncesinde 30g tepeden %-45.4, RVOL 1.0, OI 72s %-18.1, funding None)
- BARD 10.11.2026 13:00: dipten +%91.8 (öncesinde 30g tepeden %-28.4, RVOL 2.78, OI 72s %-13.2, funding -0.0421)
- INIT 01.12.2026 11:00: dipten +%88.7 (öncesinde 30g tepeden %-64.7, RVOL 0.5, OI 72s %-40.5, funding None)
- ALLO 16.09.2026 17:00: dipten +%82.0 (öncesinde 30g tepeden %-40.8, RVOL 0.71, OI 72s %None, funding 0.005)
- PORTAL 03.12.2026 09:00: dipten +%81.4 (öncesinde 30g tepeden %-50.9, RVOL 1.99, OI 72s %197.3, funding None)
- ALGO 01.12.2026 00:00: dipten +%77.7 (öncesinde 30g tepeden %-45.1, RVOL 0.64, OI 72s %-21.6, funding None)

CoinGecko'da şu an trend olanlar: VVV, ANTS, JELLYJELLY, TAO, INIT, ENA, NEAR, AVAX, DOT, AKE, GALA, ZCAT, WLFI, BTC, SOL

## İleri test defteri (canlı kaydedilen dipler, 7 gün sonra sonuçlanır; açık: 8)

- Tümü: 409 dip, %23.2 başarılı dönüş, ort 0.035R
- Kurala uyanlar: 32 dip, %18.8 başarılı, ort -0.148R
- İnternette trend olan (CoinGecko): 37 dip, %13.5 başarılı, ort -0.213R · trend olmayan: 372 dip, %24.2, ort 0.06R

Simülasyon/araştırmadır, yatırım tavsiyesi değildir.