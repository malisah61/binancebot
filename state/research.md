# V5 Araştırma Raporu — 14.12.2026 17:43 UTC

40 coin · değerlendirme 15.09.2026'dan bugüne (90 gün) · eğitim/TEST ayrımı 17.11.2026

## 1. Mevcut model: kaldıraçlı işlem sonuçları (tüm dönem)

| Periyot | Kaldıraç | İşlem | Kazanma | Ort. ROE | PF | Ort. R | Likidasyon | 100$ marjla net | Maks. DD |
|---|---|---|---|---|---|---|---|---|---|
| 15m | 5x | 28751 | %50.2 | %-0.42 | 0.87 | 0.014 | 0 | -12187.0$ | 13429.0$ |
| 15m | 10x | 28754 | %50.2 | %-0.85 | 0.87 | 0.014 | 23 | -24345.0$ | 26849.0$ |
| 30m | 5x | 14107 | %50.2 | %-0.47 | 0.9 | 0.014 | 0 | -6647.0$ | 9032.0$ |
| 30m | 10x | 14122 | %50.1 | %-1.02 | 0.89 | 0.014 | 39 | -14338.0$ | 18876.0$ |
| 1h | 5x | 6960 | %50.9 | %-0.3 | 0.95 | 0.033 | 0 | -2108.0$ | 4733.0$ |
| 1h | 10x | 6974 | %50.8 | %-0.65 | 0.95 | 0.032 | 49 | -4532.0$ | 9679.0$ |
| 4h | 5x | 1810 | %53.2 | %1.5 | 1.12 | 0.094 | 6 | 2712.0$ | 2343.0$ |
| 4h | 10x | 1823 | %52.8 | %2.63 | 1.11 | 0.093 | 59 | 4790.0$ | 4570.0$ |

PF = kâr faktörü (toplam kazanç / toplam kayıp, 1 üstü kârlı). R = risk birimi (stop mesafesi).

## 2. Göstergelerin doğruluğu (TEST dönemi)

### 15m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.034 | %48.6 | %44.3 | %51.9 | %51.5 (6707) | %51.6 (494) |
| Momentum | -0.039 | %46.8 | %44.0 | %50.0 | %50.9 (5726) | %52.9 (821) |
| Open Interest | -0.032 | %46.4 | %45.6 | %48.3 | %53.1 (2832) | %52.7 (347) |
| Hacim | -0.038 | %47.1 | %45.1 | %48.4 | %52.1 (4528) | %52.1 (720) |
| Funding+L/S | -0.007 | %46.4 | %46.1 | %63.2 | %50.2 (2138) | %51.6 (2215) |
| FVG+Likidite avı | 0.0 | %51.0 | %47.6 | %54.9 | %50.7 (3116) | %53.7 (2601) |
| VWAP | -0.012 | %49.0 | %45.0 | %52.2 | %51.6 (7246) | %51.3 (474) |

Ham göstergeler (IC, büyükten küçüğe): Z-Score -0.054, RSI -0.054, MACD yönü -0.044, Fiyat>EMA200 -0.042, OBV yönü -0.037, Bollinger sıkışma -0.037, Funding -0.034, OI değişimi -0.030, OI rejimi +0.030, Üst periyot trendi -0.029

### 30m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.033 | %48.7 | %43.0 | %52.5 | %49.3 (3190) | %51.6 (366) |
| Momentum | -0.036 | %47.2 | %43.5 | %51.1 | %49.7 (3127) | %49.8 (285) |
| Open Interest | -0.048 | %45.5 | %44.6 | %47.0 | %47.9 (1969) | %40.2 (219) |
| Hacim | -0.03 | %48.1 | %46.4 | %49.0 | %50.3 (2255) | %48.5 (237) |
| Funding+L/S | -0.005 | %47.6 | %47.3 | %62.1 | %48.4 (1032) | %50.0 (1127) |
| FVG+Likidite avı | -0.007 | %49.5 | %47.6 | %51.9 | %48.8 (1485) | %53.6 (1416) |
| VWAP | -0.004 | %50.0 | %45.4 | %53.7 | %50.4 (3559) | %45.6 (160) |

Ham göstergeler (IC, büyükten küçüğe): RVOL +0.052, Fiyat>EMA200 -0.050, OI değişimi -0.048, MACD yönü -0.046, Z-Score -0.046, Üst periyot trendi -0.044, OI rejimi +0.040, EMA dizilimi -0.039, RSI -0.039, Funding -0.035

### 1h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.065 | %48.4 | %38.9 | %52.7 | %49.1 (1510) | %56.0 (259) |
| Momentum | -0.011 | %48.8 | %43.9 | %54.0 | %51.8 (1591) | %54.9 (102) |
| Open Interest | -0.028 | %46.1 | %40.4 | %54.2 | %50.3 (1234) | %54.5 (112) |
| Hacim | -0.016 | %48.5 | %42.4 | %51.5 | %52.2 (1091) | %50.6 (79) |
| Funding+L/S | -0.019 | %46.4 | %45.6 | %80.5 | %48.0 (498) | %53.4 (573) |
| FVG+Likidite avı | 0.021 | %51.4 | %45.2 | %59.4 | %50.5 (743) | %50.8 (722) |
| VWAP | 0.014 | %51.0 | %43.8 | %56.6 | %51.8 (1634) | %36.7 (120) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma +0.095, Üst periyot trendi -0.077, EMA dizilimi -0.063, Fiyat>EMA200 -0.056, Top trader L/S -0.040, OI değişimi -0.036, Taker alım -0.027, MACD yönü +0.025, RSI -0.023, OI rejimi +0.022

### 4h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.077 | %51.8 | %43.4 | %52.6 | %52.5 (385) | %38.0 (79) |
| Momentum | -0.054 | %45.6 | %41.5 | %50.0 | %50.5 (380) | %47.6 (21) |
| Open Interest | -0.039 | %47.3 | %43.5 | %51.0 | %47.7 (354) | %53.3 (45) |
| Hacim | -0.11 | %42.1 | %38.7 | %42.8 | %49.0 (257) | %51.7 (29) |
| Funding+L/S | -0.01 | %46.7 | %45.8 | %- | %45.9 (98) | %54.3 (151) |
| FVG+Likidite avı | -0.029 | %54.2 | %48.7 | %62.9 | %44.4 (189) | %49.0 (151) |
| VWAP | -0.183 | %38.5 | %33.0 | %41.9 | %42.1 (354) | %73.4 (64) |

Ham göstergeler (IC, büyükten küçüğe): VWAP üstü/altı -0.144, RSI -0.136, RVOL -0.123, MACD yönü -0.117, Z-Score -0.116, Taker alım -0.096, FVG -0.083, Bollinger sıkışma -0.079, OI değişimi -0.071, OBV yönü -0.058

## 3. Öğrenme: yeni ağırlıklar (eğitimde bulundu, TEST'te sınandı)

| Periyot | Yöntem | Eşik | Mevcut model TEST ort. R / kazanma | Yeni model TEST ort. R / kazanma | Karar |
|---|---|---|---|---|---|
| 15m | mevcut | 74/26 | 0.024 / %51.4 (8563) | 0.003 / %50.5 (3342) | ❌ mevcut kalır |
| 30m | mevcut | 74/26 | 0.0 / %49.9 (4276) | 0.008 / %50.6 (1674) | ✅ benimsendi |
| 1h | mevcut | 74/26 | 0.015 / %50.5 (2095) | 0.029 / %51.1 (808) | ✅ benimsendi |
| 4h | IC+ | 66/34 | -0.025 / %49.1 (509) | 0.169 / %56.5 (430) | ✅ benimsendi |

Ağırlıklar:
- 15m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 30m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 1h: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 4h: Trend 42.0, Funding+L/S 3.0, FVG+Likidite avı 55.0

## 4. Strateji yarışması (yalnız canlı botun da görebildiği veriler; eğitimde seçildi, TEST'te sınandı)

### 15m — 217 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 2880 işlem, kazanma %52.6, ort R 0.039, PF 0.96

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE Üst trend (yön) ≥ 1.00), SL1.0/TP1.5-2.5 | 0.189 (1808) | 0.074 | %41.3 (721) | 0.88 | %-0.33 | %-0.67 | 0 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.51 VE VWAP'tan uzaklık ATR (yön) ≥ 2.41 VE Üst trend (yön) ≥ 1.00), SL1.0/TP1.5-2.5 | 0.189 (1808) | 0.074 | %41.3 (721) | 0.88 | %-0.33 | %-0.67 | 0 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE Trend (yön) ≥ 0.73), SL1.0/TP1.5-2.5 | 0.165 (1985) | 0.091 | %42.3 (849) | 0.9 | %-0.28 | %-0.55 | 0 |
| 4 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE ATR % ≥ 0.30), SL1.0/TP1.5-2.5 | 0.134 (1951) | 0.112 | %43.3 (880) | 0.93 | %-0.19 | %-0.38 | 0 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.51 VE VWAP'tan uzaklık ATR (yön) ≥ 2.41 VE ATR % ≥ 0.30), SL1.0/TP1.5-2.5 | 0.134 (1951) | 0.112 | %43.3 (880) | 0.93 | %-0.19 | %-0.38 | 0 |

### 30m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 1432 işlem, kazanma %52.0, ort R 0.046, PF 0.97

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.11 (1147) | -0.085 | %35.8 (478) | 0.87 | %-0.89 | %-1.72 | 4 |
| 2 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %70'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.097 (1278) | 0.067 | %42.1 (522) | 1.01 | %0.07 | %-0.22 | 7 |
| 3 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %70'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.097 (1263) | 0.09 | %42.7 (511) | 1.1 | %0.63 | %0.97 | 6 |
| 4 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.101 (1057) | -0.072 | %36.2 (431) | 0.92 | %-0.49 | %-0.98 | 2 |
| 5 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.136 (539) | -0.048 | %37.8 (225) | 0.97 | %-0.18 | %-0.37 | 0 |

### 1h — 214 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 738 işlem, kazanma %49.5, ort R 0.001, PF 0.96

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Dip-tepe konumu (yön) ≤ 0.65), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.356 (325) | 0.0 | %40.7 (172) | 1.11 | %0.67 | %1.32 | 1 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE Saat (UTC) ≥ 14.00 VE Dip-tepe konumu (yön) ≤ 0.65), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.356 (325) | 0.0 | %40.7 (172) | 1.11 | %0.67 | %1.32 | 1 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≥ 0.67 VE Momentum (yön) ≤ 0.18 VE Saat (UTC) ≥ 4.00), SL1.0/TP1.5-2.5 | 0.224 (740) | 0.029 | %39.8 (294) | 1.09 | %0.58 | %1.18 | 1 |
| 4 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP'tan uzaklık ATR (yön) ≥ 1.61 VE Momentum (yön) ≤ 0.18 VE Saat (UTC) ≥ 4.00), SL1.0/TP1.5-2.5 | 0.224 (740) | 0.029 | %39.8 (294) | 1.09 | %0.58 | %1.18 | 1 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≤ -0.14 VE RVOL ≤ 0.51 VE Trend (yön) ≥ 0.47), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.28 (364) | -0.09 | %38.0 (137) | 0.78 | %-1.51 | %-3.03 | 0 |

### 4h — 192 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 166 işlem, kazanma %58.4, ort R 0.187, PF 1.54

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤2.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.194 (532) | 0.137 | %46.5 (198) | 1.3 | %3.3 | %5.32 | 3 |
| 2 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.185 (542) | 0.076 | %41.3 (208) | 1.15 | %1.71 | %2.19 | 2 |
| 3 | Trend takibi (skor ≥74 / ≤26, VWAP'tan ≤1.0 ATR), SL1.0/TP1.5-2.5 | 0.221 (376) | 0.117 | %42.6 (136) | 1.24 | %2.5 | %5.08 | 1 |
| 4 | Trend takibi (skor ≥74 / ≤26, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.221 (376) | 0.125 | %43.0 (135) | 1.26 | %2.63 | %5.33 | 1 |
| 5 | Trend takibi (skor ≥58 / ≤42, VWAP'tan ≤2.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.184 (539) | 0.137 | %46.5 (198) | 1.3 | %3.3 | %5.32 | 3 |


## 5. 15m (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.5 (eğitim) / %41.1 (test); ort. net R -0.147 / -0.087

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| VWAP'tan uzaklık ATR (yön) | 2.674 | 2.571 | +0.052 | -0.009 | ✗ |
| VWAP bileşeni (yön) | 0.699 | 0.681 | +0.049 | +0.022 | ✗ |
| BTC 1s yönü (yön) | 0.159 | 0.203 | -0.044 | +0.020 | ✗ |
| Saat (UTC) | 11.413 | 11.586 | -0.025 | -0.028 | ✗ |
| Momentum (yön) | 0.243 | 0.253 | -0.022 | -0.035 | ✓ |
| Z-Score (yön) | 0.855 | 0.876 | -0.021 | -0.029 | ✗ |
| Agresif alım-satım (yön) | 0.016 | 0.016 | +0.013 | -0.011 | ✗ |
| Üst trend (yön) | 0.674 | 0.669 | +0.011 | -0.024 | ✗ |
| Trend (yön) | 0.777 | 0.774 | +0.009 | -0.027 | ✗ |
| Dip-tepe konumu (yön) | 0.726 | 0.727 | -0.007 | +0.000 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE ATR % ≥ 0.30 | 0.096 (6941) | 0.124 / 0.06 | 0.054 (3433) |
| Z-Score (yön) ≤ -0.51 VE VWAP'tan uzaklık ATR (yön) ≥ 2.41 VE ATR % ≥ 0.30 | 0.096 (6941) | 0.124 / 0.06 | 0.054 (3433) |
| Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE Üst trend (yön) ≥ 1.00 | 0.097 (6577) | 0.09 / 0.106 | 0.058 (2877) |
| Z-Score (yön) ≤ -0.51 VE VWAP'tan uzaklık ATR (yön) ≥ 2.41 VE Üst trend (yön) ≥ 1.00 | 0.097 (6577) | 0.09 / 0.106 | 0.058 (2877) |
| Z-Score (yön) ≤ -0.51 VE VWAP bileşeni (yön) ≥ 0.83 VE Trend (yön) ≥ 0.73 | 0.082 (7204) | 0.076 / 0.091 | 0.053 (3207) |

## 5. 15m (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.7 (eğitim) / %39.9 (test); ort. net R -0.143 / -0.107

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| VWAP'tan uzaklık ATR (yön) | 2.667 | 2.583 | +0.043 | +0.021 | ✗ |
| VWAP bileşeni (yön) | 0.695 | 0.681 | +0.039 | +0.040 | ✓ |
| BTC 1s yönü (yön) | 0.191 | 0.222 | -0.032 | -0.011 | ✗ |
| Momentum (yön) | 0.255 | 0.265 | -0.024 | -0.039 | ✓ |
| Z-Score (yön) | 0.889 | 0.913 | -0.023 | -0.043 | ✓ |
| RSI (yön, 50 merkez) | 9.154 | 9.285 | -0.016 | -0.017 | ✗ |
| RVOL | 1.128 | 1.154 | -0.011 | -0.000 | ✗ |
| Dip-tepe konumu (yön) | 0.729 | 0.731 | -0.011 | +0.028 | ✗ |
| Likidite avı (yön) | -0.215 | -0.222 | +0.011 | -0.003 | ✗ |
| Saat (UTC) | 11.408 | 11.463 | -0.008 | -0.066 | ✓ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Z-Score (yön) ≤ -0.47 VE VWAP bileşeni (yön) ≥ 0.74 VE ATR % ≥ 0.42 | 0.087 (5906) | 0.092 / 0.081 | 0.103 (2889) |
| Z-Score (yön) ≤ -0.47 VE VWAP'tan uzaklık ATR (yön) ≥ 1.92 VE ATR % ≥ 0.42 | 0.087 (5906) | 0.092 / 0.081 | 0.103 (2889) |
| Z-Score (yön) ≤ -0.47 VE VWAP bileşeni (yön) ≥ 0.84 | 0.039 (5683) | 0.023 / 0.059 | 0.064 (2644) |
| Z-Score (yön) ≤ -0.47 VE VWAP'tan uzaklık ATR (yön) ≥ 2.42 | 0.039 (5683) | 0.023 / 0.059 | 0.064 (2644) |
| Z-Score (yön) ≤ -0.47 VE Saat (UTC) ≤ 7.00 | 0.018 (5600) | 0.01 / 0.026 | 0.332 (2250) |

## 5. 1h (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %42.3 (eğitim) / %41.3 (test); ort. net R 0.01 / 0.001

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.707 | 0.666 | +0.079 | +0.105 | ✓ |
| Trend (yön) | 0.794 | 0.769 | +0.067 | +0.083 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 1.082 | 1.031 | +0.046 | +0.055 | ✓ |
| VWAP bileşeni (yön) | 0.408 | 0.392 | +0.043 | +0.072 | ✓ |
| ATR % | 1.469 | 1.504 | -0.040 | -0.030 | ✓ |
| Dip-tepe konumu (yön) | 0.73 | 0.724 | +0.035 | +0.103 | ✓ |
| Hacim (yön) | 0.189 | 0.181 | +0.032 | +0.042 | ✓ |
| RVOL | 1.073 | 1.127 | -0.030 | +0.012 | ✗ |
| Likidite avı (yön) | -0.249 | -0.231 | -0.029 | -0.044 | ✓ |
| RSI (yön, 50 merkez) | 10.062 | 9.858 | +0.026 | +0.038 | ✓ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| VWAP bileşeni (yön) ≥ 0.67 VE Momentum (yön) ≤ 0.18 VE Saat (UTC) ≥ 4.00 | 0.257 (2723) | 0.233 / 0.288 | -0.025 (1009) |
| VWAP'tan uzaklık ATR (yön) ≥ 1.61 VE Momentum (yön) ≤ 0.18 VE Saat (UTC) ≥ 4.00 | 0.257 (2723) | 0.233 / 0.288 | -0.025 (1009) |
| VWAP bileşeni (yön) ≥ 0.57 | 0.072 (20694) | 0.035 / 0.113 | 0.029 (8767) |
| VWAP'tan uzaklık ATR (yön) ≥ 1.30 | 0.072 (20694) | 0.035 / 0.113 | 0.029 (8767) |
| VWAP bileşeni (yön) ≥ 0.67 VE Momentum (yön) ≤ 0.18 | 0.179 (3284) | 0.144 / 0.226 | 0.003 (1230) |

## 5. 1h (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %42.2 (eğitim) / %40.6 (test); ort. net R 0.002 / -0.02

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.704 | 0.66 | +0.085 | +0.069 | ✓ |
| Trend (yön) | 0.793 | 0.765 | +0.075 | +0.031 | ✓ |
| RVOL | 1.112 | 1.177 | -0.043 | +0.023 | ✗ |
| Saat (UTC) | 11.708 | 11.501 | +0.030 | +0.021 | ✗ |
| BTC 1s yönü (yön) | 0.299 | 0.271 | +0.029 | -0.020 | ✗ |
| VWAP bileşeni (yön) | 0.401 | 0.408 | -0.020 | +0.076 | ✗ |
| Momentum (yön) | 0.289 | 0.296 | -0.019 | +0.061 | ✗ |
| Z-Score (yön) | 0.987 | 1.004 | -0.018 | +0.075 | ✗ |
| Dip-tepe konumu (yön) | 0.728 | 0.731 | -0.016 | +0.027 | ✗ |
| Agresif alım-satım (yön) | 0.011 | 0.012 | -0.015 | +0.039 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Dip-tepe konumu (yön) ≤ 0.65 | 0.292 (1124) | 0.101 / 0.43 | -0.135 (477) |
| VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE Saat (UTC) ≥ 14.00 VE Dip-tepe konumu (yön) ≤ 0.65 | 0.292 (1124) | 0.101 / 0.43 | -0.135 (477) |
| VWAP bileşeni (yön) ≤ -0.14 VE RVOL ≤ 0.51 VE Trend (yön) ≥ 0.47 | 0.29 (1135) | 0.321 / 0.263 | -0.29 (480) |
| VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE RVOL ≤ 0.51 VE Trend (yön) ≥ 0.47 | 0.29 (1135) | 0.321 / 0.263 | -0.29 (480) |
| VWAP bileşeni (yön) ≤ -0.14 VE RVOL ≤ 0.51 VE Momentum (yön) ≤ 0.38 | 0.275 (1158) | 0.294 / 0.258 | -0.301 (540) |

IC (bilgi katsayısı): gösterge puanı ile sonraki getiri arasındaki sıralama korelasyonu. Piyasada 0.02–0.05 bile anlamlıdır; negatif ise gösterge ters çalışıyor demektir.
Geçmiş performans geleceği garanti etmez.