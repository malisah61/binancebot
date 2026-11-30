# V5 Araştırma Raporu — 30.11.2026 11:54 UTC

40 coin · değerlendirme 01.09.2026'dan bugüne (90 gün) · eğitim/TEST ayrımı 03.11.2026

## 1. Mevcut model: kaldıraçlı işlem sonuçları (tüm dönem)

| Periyot | Kaldıraç | İşlem | Kazanma | Ort. ROE | PF | Ort. R | Likidasyon | 100$ marjla net | Maks. DD |
|---|---|---|---|---|---|---|---|---|---|
| 15m | 5x | 29149 | %50.2 | %-0.41 | 0.87 | 0.017 | 0 | -11924.0$ | 13328.0$ |
| 15m | 10x | 29158 | %50.2 | %-0.84 | 0.86 | 0.017 | 13 | -24433.0$ | 27156.0$ |
| 30m | 5x | 14377 | %50.3 | %-0.43 | 0.9 | 0.016 | 1 | -6213.0$ | 7536.0$ |
| 30m | 10x | 14385 | %50.3 | %-0.88 | 0.9 | 0.016 | 20 | -12720.0$ | 14995.0$ |
| 1h | 5x | 7103 | %50.2 | %-0.29 | 0.95 | 0.024 | 0 | -2071.0$ | 4076.0$ |
| 1h | 10x | 7118 | %50.2 | %-0.62 | 0.95 | 0.024 | 25 | -4384.0$ | 8391.0$ |
| 4h | 5x | 1855 | %53.4 | %1.97 | 1.18 | 0.094 | 1 | 3645.0$ | 1336.0$ |
| 4h | 10x | 1858 | %53.2 | %4.01 | 1.18 | 0.095 | 22 | 7456.0$ | 2683.0$ |

PF = kâr faktörü (toplam kazanç / toplam kayıp, 1 üstü kârlı). R = risk birimi (stop mesafesi).

## 2. Göstergelerin doğruluğu (TEST dönemi)

### 15m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.046 | %48.6 | %40.4 | %53.2 | %51.7 (6708) | %59.0 (478) |
| Momentum | -0.042 | %46.4 | %41.5 | %51.8 | %51.9 (5730) | %52.7 (863) |
| Open Interest | -0.023 | %47.1 | %46.2 | %49.2 | %55.9 (2642) | %46.5 (383) |
| Hacim | -0.039 | %48.2 | %43.1 | %51.0 | %53.2 (4741) | %51.0 (657) |
| Funding+L/S | -0.031 | %44.2 | %43.5 | %55.2 | %47.7 (2505) | %55.4 (3133) |
| FVG+Likidite avı | 0.001 | %51.0 | %47.4 | %55.6 | %52.0 (3168) | %52.3 (2562) |
| VWAP | -0.01 | %49.4 | %42.2 | %54.2 | %52.1 (7282) | %49.0 (449) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma -0.061, Z-Score -0.052, Üst periyot trendi -0.050, EMA dizilimi -0.048, RSI -0.046, MACD yönü -0.042, Fiyat>EMA200 -0.041, OBV yönü -0.030, OI rejimi +0.026, Top trader L/S -0.022

### 30m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.042 | %50.7 | %40.6 | %55.0 | %48.4 (3275) | %56.6 (355) |
| Momentum | -0.024 | %47.4 | %40.8 | %54.2 | %50.4 (3013) | %49.0 (308) |
| Open Interest | -0.028 | %46.6 | %46.0 | %47.6 | %47.9 (1885) | %45.8 (240) |
| Hacim | -0.06 | %47.2 | %39.9 | %50.3 | %49.0 (2410) | %48.8 (207) |
| Funding+L/S | -0.033 | %43.9 | %43.1 | %55.4 | %45.7 (1174) | %51.1 (1681) |
| FVG+Likidite avı | -0.006 | %49.4 | %45.3 | %55.0 | %49.4 (1470) | %51.9 (1373) |
| VWAP | -0.001 | %50.5 | %41.9 | %56.2 | %49.6 (3530) | %45.7 (175) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma -0.052, EMA dizilimi -0.051, Fiyat>EMA200 -0.049, Üst periyot trendi -0.045, OBV yönü -0.039, RVOL +0.037, OI rejimi +0.037, RSI -0.035, Z-Score -0.035, Taker alım -0.031

### 1h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.085 | %51.6 | %35.5 | %55.9 | %48.6 (1594) | %56.5 (237) |
| Momentum | -0.023 | %48.0 | %39.9 | %56.2 | %51.5 (1558) | %50.0 (108) |
| Open Interest | -0.049 | %44.6 | %38.4 | %52.2 | %48.7 (1239) | %57.4 (136) |
| Hacim | -0.078 | %46.6 | %30.2 | %51.6 | %45.5 (1159) | %48.3 (60) |
| Funding+L/S | -0.038 | %42.8 | %42.0 | %54.9 | %42.7 (581) | %54.2 (818) |
| FVG+Likidite avı | 0.026 | %51.0 | %43.1 | %63.8 | %50.5 (717) | %48.6 (747) |
| VWAP | -0.008 | %50.1 | %38.6 | %57.3 | %49.8 (1620) | %54.1 (133) |

Ham göstergeler (IC, büyükten küçüğe): Üst periyot trendi -0.092, EMA dizilimi -0.076, Taker alım -0.062, RSI -0.061, Fiyat>EMA200 -0.059, RVOL +0.055, Bollinger sıkışma +0.053, OI değişimi -0.047, Z-Score -0.046, OBV yönü -0.045

### 4h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.07 | %57.9 | %42.3 | %59.0 | %61.4 (412) | %34.4 (61) |
| Momentum | -0.092 | %45.5 | %37.5 | %52.9 | %59.1 (364) | %61.9 (21) |
| Open Interest | -0.059 | %48.1 | %38.4 | %54.8 | %55.6 (356) | %55.6 (54) |
| Hacim | -0.164 | %45.7 | %24.1 | %49.0 | %58.2 (261) | %64.3 (28) |
| Funding+L/S | -0.027 | %41.1 | %40.0 | %57.8 | %41.2 (97) | %64.1 (223) |
| FVG+Likidite avı | 0.08 | %55.4 | %49.5 | %72.5 | %61.5 (213) | %54.1 (148) |
| VWAP | -0.175 | %46.0 | %26.5 | %52.7 | %52.9 (374) | %76.5 (34) |

Ham göstergeler (IC, büyükten küçüğe): Z-Score -0.156, MACD yönü -0.154, RSI -0.148, VWAP üstü/altı -0.142, Likidite avı +0.111, OBV yönü -0.105, Bollinger sıkışma -0.077, Taker alım -0.070, Top trader L/S -0.056, OI değişimi -0.055

## 3. Öğrenme: yeni ağırlıklar (eğitimde bulundu, TEST'te sınandı)

| Periyot | Yöntem | Eşik | Mevcut model TEST ort. R / kazanma | Yeni model TEST ort. R / kazanma | Karar |
|---|---|---|---|---|---|
| 15m | mevcut | 74/26 | 0.043 / %51.8 (8533) | 0.035 / %51.4 (3261) | ❌ mevcut kalır |
| 30m | mevcut | 74/26 | 0.02 / %50.0 (4256) | 0.056 / %52.0 (1637) | ✅ benimsendi |
| 1h | IC+ | 70/30 | 0.036 / %49.9 (2121) | -0.003 / %49.1 (629) | ❌ mevcut kalır |
| 4h | IC+ | 62/38 | 0.196 / %57.0 (509) | 0.357 / %65.0 (512) | ✅ benimsendi |

Ağırlıklar:
- 15m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 30m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 1h: Hacim 58.9, FVG+Likidite avı 41.1
- 4h: Trend 30.2, FVG+Likidite avı 69.8

## 4. Strateji yarışması (yalnız canlı botun da görebildiği veriler; eğitimde seçildi, TEST'te sınandı)

### 15m — 208 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 2910 işlem, kazanma %51.7, ort R 0.046, PF 0.95

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Likidite avı tersine dönüş +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.045 (3940) | 0.008 | %40.6 (1607) | 0.78 | %-0.61 | %-1.21 | 1 |
| 2 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.056 (1878) | 0.009 | %39.3 (754) | 0.94 | %-0.29 | %-0.53 | 2 |
| 3 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, 0.5 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.056 (1878) | 0.009 | %39.3 (754) | 0.94 | %-0.29 | %-0.53 | 2 |
| 4 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.0R / 2.0R) | 0.043 (2790) | -0.022 | %47.3 (1155) | 0.92 | %-0.25 | %-0.57 | 3 |
| 5 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.0R / 2.0R) | 0.052 (1749) | -0.003 | %47.1 (694) | 0.93 | %-0.22 | %-0.41 | 2 |

### 30m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 1440 işlem, kazanma %53.1, ort R 0.093, PF 1.03

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.106 (580) | -0.041 | %37.3 (225) | 0.92 | %-0.34 | %-0.67 | 0 |
| 2 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.105 (591) | -0.036 | %37.6 (229) | 0.92 | %-0.38 | %-0.75 | 0 |
| 3 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75), SL1.0/TP1.5-2.5 | 0.144 (298) | 0.036 | %39.5 (114) | 0.83 | %-0.93 | %-1.58 | 1 |
| 4 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75, likidite avı şart), SL1.0/TP1.5-2.5 | 0.219 (112) | -0.24 | %29.4 (51) | 0.47 | %-3.36 | %-6.73 | 0 |
| 5 | Ortalamaya dönüş (|Z|≥2.5, RSI 25/75, likidite avı şart), SL1.0/TP1.5-2.5 | 0.14 (255) | -0.202 | %31.4 (121) | 0.54 | %-2.46 | %-4.92 | 0 |

### 1h — 217 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 746 işlem, kazanma %56.0, ort R 0.171, PF 1.19

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Trend takibi (skor ≥58 / ≤42) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.087 (2032) | 0.193 | %46.3 (848) | 1.16 | %0.79 | %1.59 | 1 |
| 2 | Trend takibi (skor ≥58 / ≤42), SL1.0/TP1.5-2.5 | 0.084 (2040) | 0.181 | %45.8 (854) | 1.14 | %0.69 | %1.39 | 1 |
| 3 | Trend takibi (skor ≥66 / ≤34), SL1.0/TP1.5-2.5 | 0.083 (2039) | 0.176 | %45.7 (855) | 1.13 | %0.65 | %1.31 | 1 |
| 4 | Trend takibi (skor ≥66 / ≤34) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.083 (2034) | 0.188 | %46.2 (848) | 1.15 | %0.73 | %1.48 | 1 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≥ 0.84 VE Z-Score (yön) ≤ 1.74 VE Trend (yön) ≥ 0.73), SL1.0/TP1.5-2.5 | 0.171 (442) | 0.29 | %47.0 (200) | 1.34 | %1.96 | %3.22 | 2 |

### 4h — 190 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 193 işlem, kazanma %63.7, ort R 0.373, PF 1.78

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR), SL1.0/TP1.5-2.5 | 0.108 (509) | 0.318 | %50.8 (240) | 1.4 | %3.48 | %7.42 | 3 |
| 2 | Trend takibi (skor ≥58 / ≤42, VWAP'tan ≤2.0 ATR), SL1.0/TP1.5-2.5 | 0.102 (534) | 0.36 | %51.6 (221) | 1.42 | %3.71 | %7.6 | 2 |
| 3 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤2.0 ATR), SL1.0/TP1.5-2.5 | 0.102 (534) | 0.36 | %51.6 (221) | 1.42 | %3.71 | %7.6 | 2 |
| 4 | Trend takibi (skor ≥58 / ≤42, VWAP'tan ≤1.0 ATR), SL1.0/TP1.5-2.5 | 0.1 (528) | 0.302 | %50.0 (244) | 1.36 | %3.2 | %6.86 | 3 |
| 5 | Trend takibi (skor ≥58 / ≤42), SL1.0/TP1.5-2.5 | 0.099 (518) | 0.337 | %51.9 (214) | 1.49 | %4.27 | %7.22 | 3 |


## 5. 15m (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.8 (eğitim) / %40.9 (test); ort. net R -0.148 / -0.098

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| BTC 1s yönü (yön) | 0.155 | 0.184 | -0.029 | -0.037 | ✓ |
| VWAP bileşeni (yön) | 0.693 | 0.683 | +0.027 | +0.053 | ✓ |
| Z-Score (yön) | 0.85 | 0.876 | -0.026 | -0.042 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 2.617 | 2.568 | +0.025 | +0.017 | ✗ |
| Momentum (yön) | 0.242 | 0.252 | -0.022 | -0.045 | ✓ |
| Dip-tepe konumu (yön) | 0.723 | 0.726 | -0.017 | +0.036 | ✗ |
| Üst trend (yön) | 0.669 | 0.662 | +0.014 | +0.001 | ✗ |
| Saat (UTC) | 11.579 | 11.489 | +0.013 | -0.082 | ✗ |
| Agresif alım-satım (yön) | 0.015 | 0.015 | +0.008 | +0.004 | ✗ |
| Likidite avı (yön) | -0.204 | -0.208 | +0.008 | +0.027 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| ATR % ≥ 0.82 VE Saat (UTC) ≥ 21.00 VE Dip-tepe konumu (yön) ≥ 0.58 | 0.041 (6478) | 0.005 / 0.089 | -0.06 (3199) |

## 5. 15m (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %40.0 (eğitim) / %40.2 (test); ort. net R -0.143 / -0.108

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| VWAP bileşeni (yön) | 0.696 | 0.682 | +0.039 | +0.051 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 2.647 | 2.573 | +0.037 | +0.028 | ✗ |
| BTC 1s yönü (yön) | 0.178 | 0.204 | -0.027 | -0.066 | ✓ |
| Momentum (yön) | 0.254 | 0.265 | -0.026 | -0.057 | ✓ |
| Z-Score (yön) | 0.885 | 0.912 | -0.026 | -0.043 | ✓ |
| Saat (UTC) | 11.501 | 11.329 | +0.025 | -0.071 | ✗ |
| Dip-tepe konumu (yön) | 0.727 | 0.73 | -0.017 | +0.043 | ✗ |
| ATR % | 0.718 | 0.71 | +0.017 | -0.003 | ✗ |
| RSI (yön, 50 merkez) | 9.167 | 9.275 | -0.014 | -0.024 | ✗ |
| Üst trend (yön) | 0.669 | 0.662 | +0.013 | -0.006 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|

## 5. 1h (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %41.3 (eğitim) / %45.2 (test); ort. net R -0.025 / 0.125

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Hacim (yön) | 0.185 | 0.171 | +0.061 | -0.059 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 1.092 | 1.034 | +0.054 | +0.040 | ✓ |
| VWAP bileşeni (yön) | 0.414 | 0.395 | +0.051 | +0.060 | ✓ |
| ATR % | 1.447 | 1.475 | -0.034 | +0.023 | ✗ |
| Üst trend (yön) | 0.661 | 0.644 | +0.032 | +0.149 | ✓ |
| Trend (yön) | 0.763 | 0.752 | +0.028 | +0.123 | ✓ |
| Dip-tepe konumu (yön) | 0.727 | 0.723 | +0.024 | +0.136 | ✓ |
| Likidite avı (yön) | -0.235 | -0.221 | -0.023 | -0.019 | ✗ |
| RVOL | 1.069 | 1.098 | -0.021 | -0.086 | ✓ |
| RSI (yön, 50 merkez) | 9.786 | 9.632 | +0.020 | -0.006 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| VWAP bileşeni (yön) ≥ 0.84 VE Z-Score (yön) ≤ 1.74 VE Trend (yön) ≥ 0.73 | 0.225 (1717) | 0.254 / 0.197 | 0.199 (812) |
| VWAP'tan uzaklık ATR (yön) ≥ 2.48 VE Z-Score (yön) ≤ 1.74 VE Trend (yön) ≥ 0.73 | 0.225 (1717) | 0.254 / 0.197 | 0.199 (812) |
| VWAP bileşeni (yön) ≥ 0.84 VE Z-Score (yön) ≤ 1.74 VE Hacim (yön) ≥ 0.24 | 0.233 (1580) | 0.171 / 0.285 | 0.144 (753) |
| VWAP'tan uzaklık ATR (yön) ≥ 2.48 VE Z-Score (yön) ≤ 1.74 VE Hacim (yön) ≥ 0.24 | 0.233 (1580) | 0.171 / 0.285 | 0.144 (753) |
| VWAP bileşeni (yön) ≥ 0.84 VE RVOL ≤ 1.12 VE Hacim (yön) ≥ 0.24 | 0.218 (1765) | 0.151 / 0.274 | 0.16 (819) |

## 5. 1h (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %41.6 (eğitim) / %41.8 (test); ort. net R -0.023 / 0.034

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Hacim (yön) | 0.184 | 0.172 | +0.050 | -0.057 | ✗ |
| Üst trend (yön) | 0.662 | 0.643 | +0.037 | +0.155 | ✓ |
| Trend (yön) | 0.765 | 0.752 | +0.035 | +0.122 | ✓ |
| Likidite avı (yön) | -0.239 | -0.227 | -0.020 | -0.006 | ✗ |
| BTC 1s yönü (yön) | 0.26 | 0.241 | +0.020 | -0.022 | ✗ |
| Momentum (yön) | 0.298 | 0.306 | -0.018 | +0.056 | ✗ |
| Dip-tepe konumu (yön) | 0.726 | 0.729 | -0.017 | +0.104 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 1.086 | 1.069 | +0.016 | +0.029 | ✗ |
| RVOL | 1.114 | 1.138 | -0.015 | -0.039 | ✓ |
| Agresif alım-satım (yön) | 0.011 | 0.01 | +0.015 | +0.003 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| VWAP bileşeni (yön) ≥ 0.85 VE Saat (UTC) ≤ 12.00 VE RVOL ≤ 2.03 | 0.224 (1494) | 0.34 / 0.076 | -0.011 (732) |
| VWAP'tan uzaklık ATR (yön) ≥ 2.50 VE Saat (UTC) ≤ 12.00 VE RVOL ≤ 2.03 | 0.224 (1494) | 0.34 / 0.076 | -0.011 (732) |
| Dip-tepe konumu (yön) ≤ 0.49 VE VWAP bileşeni (yön) ≥ 0.23 VE Agresif alım-satım (yön) ≤ 0.05 | 0.234 (1146) | 0.449 / 0.03 | -0.119 (370) |
| Dip-tepe konumu (yön) ≤ 0.49 VE VWAP'tan uzaklık ATR (yön) ≥ 0.46 VE Agresif alım-satım (yön) ≤ 0.05 | 0.234 (1146) | 0.449 / 0.03 | -0.119 (370) |
| Dip-tepe konumu (yön) ≤ 0.49 VE Saat (UTC) ≥ 16.00 | 0.199 (1226) | 0.338 / 0.077 | 0.064 (489) |

IC (bilgi katsayısı): gösterge puanı ile sonraki getiri arasındaki sıralama korelasyonu. Piyasada 0.02–0.05 bile anlamlıdır; negatif ise gösterge ters çalışıyor demektir.
Geçmiş performans geleceği garanti etmez.