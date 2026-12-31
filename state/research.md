# V5 Araştırma Raporu — 31.12.2026 09:37 UTC

40 coin · değerlendirme 02.10.2026'dan bugüne (90 gün) · eğitim/TEST ayrımı 04.12.2026

## 1. Mevcut model: kaldıraçlı işlem sonuçları (tüm dönem)

| Periyot | Kaldıraç | İşlem | Kazanma | Ort. ROE | PF | Ort. R | Likidasyon | 100$ marjla net | Maks. DD |
|---|---|---|---|---|---|---|---|---|---|
| 15m | 5x | 29860 | %49.7 | %-0.4 | 0.86 | 0.02 | 0 | -12042.0$ | 12737.0$ |
| 15m | 10x | 29862 | %49.7 | %-0.81 | 0.86 | 0.02 | 6 | -24238.0$ | 25458.0$ |
| 30m | 5x | 14786 | %49.6 | %-0.5 | 0.88 | 0.012 | 0 | -7364.0$ | 8417.0$ |
| 30m | 10x | 14790 | %49.6 | %-1.01 | 0.88 | 0.012 | 13 | -14889.0$ | 16880.0$ |
| 1h | 5x | 7249 | %50.4 | %-0.3 | 0.95 | 0.027 | 0 | -2187.0$ | 3399.0$ |
| 1h | 10x | 7252 | %50.3 | %-0.67 | 0.94 | 0.027 | 17 | -4853.0$ | 7062.0$ |
| 4h | 5x | 1842 | %51.0 | %0.24 | 1.02 | 0.035 | 1 | 440.0$ | 2108.0$ |
| 4h | 10x | 1845 | %50.9 | %0.6 | 1.03 | 0.037 | 20 | 1100.0$ | 4178.0$ |

PF = kâr faktörü (toplam kazanç / toplam kayıp, 1 üstü kârlı). R = risk birimi (stop mesafesi).

## 2. Göstergelerin doğruluğu (TEST dönemi)

### 15m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | 0.005 | %49.4 | %48.5 | %50.2 | %47.4 (7264) | %47.0 (477) |
| Momentum | 0.01 | %49.0 | %48.5 | %49.6 | %47.2 (6324) | %45.9 (946) |
| Open Interest | 0.007 | %48.2 | %47.3 | %51.4 | %51.0 (2617) | %49.0 (300) |
| Hacim | -0.007 | %49.8 | %48.7 | %50.5 | %51.1 (4670) | %49.5 (770) |
| Funding+L/S | -0.019 | %47.5 | %47.8 | %39.2 | %50.6 (2946) | %51.3 (2836) |
| FVG+Likidite avı | 0.012 | %49.1 | %48.3 | %49.9 | %50.0 (3311) | %52.1 (2632) |
| VWAP | 0.016 | %50.0 | %48.6 | %51.1 | %50.4 (7427) | %54.3 (464) |

Ham göstergeler (IC, büyükten küçüğe): FVG +0.022, OBV yönü -0.015, Top trader L/S -0.011, RVOL +0.011, OI rejimi -0.011, Global L/S +0.010, VWAP üstü/altı +0.009, MACD yönü -0.009, EMA dizilimi +0.009, Bollinger sıkışma +0.008

### 30m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.002 | %49.2 | %48.0 | %50.3 | %48.9 (3392) | %57.7 (338) |
| Momentum | 0.01 | %50.0 | %48.4 | %51.7 | %53.3 (3090) | %48.0 (344) |
| Open Interest | -0.003 | %47.1 | %46.6 | %48.0 | %52.8 (1800) | %42.1 (261) |
| Hacim | 0.026 | %51.9 | %49.9 | %53.0 | %53.9 (2206) | %47.6 (269) |
| Funding+L/S | -0.022 | %47.4 | %47.8 | %37.3 | %51.1 (1496) | %53.6 (1407) |
| FVG+Likidite avı | -0.002 | %48.3 | %47.3 | %49.4 | %53.5 (1502) | %52.6 (1430) |
| VWAP | 0.022 | %50.5 | %49.0 | %51.7 | %51.4 (3551) | %56.0 (200) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma +0.066, FVG +0.038, OBV yönü +0.035, MACD yönü +0.025, Likidite avı -0.024, VWAP üstü/altı +0.024, Fiyat>EMA200 -0.021, RSI +0.017, Top trader L/S -0.014, OI rejimi -0.012

### 1h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.031 | %47.0 | %45.0 | %48.4 | %50.0 (1592) | %52.4 (231) |
| Momentum | 0.067 | %52.2 | %49.5 | %55.4 | %52.0 (1614) | %36.9 (122) |
| Open Interest | 0.034 | %49.5 | %47.0 | %53.7 | %52.1 (1160) | %54.7 (117) |
| Hacim | 0.014 | %51.0 | %46.0 | %53.6 | %52.6 (1039) | %48.9 (92) |
| Funding+L/S | -0.03 | %46.2 | %46.8 | %32.6 | %50.5 (728) | %51.2 (691) |
| FVG+Likidite avı | -0.006 | %49.9 | %46.3 | %54.3 | %49.7 (717) | %53.1 (708) |
| VWAP | 0.025 | %50.4 | %47.8 | %52.5 | %50.8 (1602) | %53.5 (159) |

Ham göstergeler (IC, büyükten küçüğe): RVOL -0.078, MACD yönü +0.068, Üst periyot trendi -0.047, Z-Score +0.046, EMA dizilimi -0.044, Bollinger sıkışma -0.037, OI rejimi -0.030, Top trader L/S -0.026, Fiyat>EMA200 -0.025, OI değişimi +0.024

### 4h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.049 | %46.0 | %43.4 | %46.9 | %49.6 (363) | %48.8 (80) |
| Momentum | -0.014 | %48.8 | %47.8 | %50.0 | %49.8 (410) | %44.4 (18) |
| Open Interest | -0.023 | %48.7 | %48.3 | %49.1 | %48.9 (397) | %50.0 (28) |
| Hacim | -0.103 | %40.0 | %43.4 | %39.1 | %44.8 (241) | %62.5 (16) |
| Funding+L/S | -0.031 | %47.3 | %48.0 | %28.6 | %52.9 (155) | %47.9 (192) |
| FVG+Likidite avı | 0.057 | %55.9 | %59.5 | %51.6 | %54.6 (194) | %40.3 (144) |
| VWAP | -0.1 | %43.9 | %43.5 | %44.1 | %47.4 (392) | %58.5 (41) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma -0.134, RSI -0.116, OBV yönü -0.086, Likidite avı +0.085, Z-Score -0.068, VWAP üstü/altı -0.067, OI değişimi -0.051, OI rejimi +0.042, EMA dizilimi -0.041, Üst periyot trendi -0.040

## 3. Öğrenme: yeni ağırlıklar (eğitimde bulundu, TEST'te sınandı)

| Periyot | Yöntem | Eşik | Mevcut model TEST ort. R / kazanma | Yeni model TEST ort. R / kazanma | Karar |
|---|---|---|---|---|---|
| 15m | mevcut | 55/45 | 0.024 / %47.9 (9152) | 0.014 / %47.4 (9536) | ❌ mevcut kalır |
| 30m | mevcut | 74/26 | 0.04 / %50.1 (4426) | 0.071 / %51.9 (1575) | ✅ benimsendi |
| 1h | IC+ | 55/45 | 0.015 / %50.2 (2138) | 0.002 / %49.0 (2184) | ❌ mevcut kalır |
| 4h | mevcut | 55/45 | -0.009 / %49.7 (519) | 0.053 / %52.5 (547) | ✅ benimsendi |

Ağırlıklar:
- 15m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 30m: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5
- 1h: FVG+Likidite avı 100.0
- 4h: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5

## 4. Strateji yarışması (yalnız canlı botun da görebildiği veriler; eğitimde seçildi, TEST'te sınandı)

### 15m — 210 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 2956 işlem, kazanma %52.0, ort R 0.066, PF 0.97

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Trend (yön) ≤ 0.17 VE ATR % ≥ 0.53 VE Saat (UTC) ≥ 9.00), SL1.0/TP1.5-2.5 | 0.121 (2402) | 0.111 | %43.7 (1121) | 1.04 | %0.12 | %0.24 | 0 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Trend (yön) ≤ 0.17 VE RSI (yön, 50 merkez) ≥ 10.49 VE ATR % ≥ 0.31), SL1.0/TP1.5-2.5 | 0.115 (2341) | -0.002 | %39.8 (1122) | 0.8 | %-0.51 | %-1.02 | 0 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Trend (yön) ≤ 0.17 VE ATR % ≥ 0.59), SL1.0/TP1.5-2.5 | 0.062 (3170) | 0.055 | %42.1 (1438) | 0.95 | %-0.16 | %-0.31 | 0 |
| 4 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75, likidite avı şart), SL1.0/TP1.5-2.5 | 0.126 (147) | 0.147 | %44.1 (68) | 0.95 | %-0.17 | %-0.33 | 0 |
| 5 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, 0.5 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde +BTC trendi aynı yönde | 0.041 (1270) | -0.084 | %37.5 (506) | 0.81 | %-1.05 | %-2.3 | 5 |

### 30m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 1461 işlem, kazanma %53.3, ort R 0.103, PF 1.09

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %70'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.08 (1465) | 0.072 | %42.2 (612) | 1.09 | %0.61 | %1.64 | 6 |
| 2 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %70'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.074 (1619) | 0.073 | %41.9 (677) | 1.08 | %0.53 | %1.75 | 6 |
| 3 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %70'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.077 (1473) | 0.072 | %42.1 (617) | 1.11 | %0.72 | %1.86 | 6 |
| 4 | Trend takibi (skor ≥66 / ≤34) +üst trend yönünde +FVG/likidite aynı yönde +BTC trendi aynı yönde, SL1.0/TP1.5-2.5 | 0.046 (3407) | 0.07 | %42.5 (1491) | 0.92 | %-0.27 | %-0.54 | 0 |
| 5 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %70'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.065 (1622) | 0.071 | %42.2 (671) | 1.1 | %0.67 | %1.78 | 7 |

### 1h — 214 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 724 işlem, kazanma %53.3, ort R 0.057, PF 1.06

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE Momentum (yön) ≤ 0.55), SL1.0/TP1.5-2.5 | 0.342 (615) | 0.053 | %41.7 (345) | 0.93 | %-0.31 | %-0.62 | 1 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE VWAP bileşeni (yön) ≤ 0.58), SL1.0/TP1.5-2.5 | 0.277 (662) | 0.111 | %43.9 (355) | 1.04 | %0.16 | %0.32 | 1 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE VWAP'tan uzaklık ATR (yön) ≤ 1.33), SL1.0/TP1.5-2.5 | 0.277 (662) | 0.111 | %43.9 (355) | 1.04 | %0.16 | %0.32 | 1 |
| 4 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE Trend (yön) ≥ 0.73), SL1.0/TP1.5-2.5 | 0.281 (576) | 0.098 | %43.7 (327) | 1.02 | %0.09 | %0.16 | 1 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.89 VE RSI (yön, 50 merkez) ≤ 13.44 VE Momentum (yön) ≤ 0.86), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.284 (422) | 0.036 | %41.4 (249) | 1.01 | %0.04 | %0.07 | 0 |

### 4h — 181 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 174 işlem, kazanma %50.6, ort R 0.072, PF 1.21

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Likidite avı tersine dönüş +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.419 (195) | 0.152 | %43.1 (102) | 1.22 | %1.95 | %4.28 | 1 |
| 2 | Likidite avı tersine dönüş +üst trend yönünde, SL1.5/TP1.5-3.0 | 0.415 (182) | 0.111 | %52.7 (91) | 1.23 | %2.42 | %5.93 | 2 |
| 3 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR), SL1.0/TP1.5-2.5 | 0.226 (517) | 0.168 | %44.5 (182) | 1.47 | %4.23 | %8.45 | 0 |
| 4 | Trend takibi (skor ≥58 / ≤42, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.221 (535) | 0.146 | %43.9 (187) | 1.36 | %3.38 | %6.75 | 1 |
| 5 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.225 (514) | 0.171 | %44.7 (179) | 1.48 | %4.24 | %8.48 | 0 |


## 5. 15m (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.8 (eğitim) / %42.0 (test); ort. net R -0.145 / -0.062

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| VWAP bileşeni (yön) | 0.704 | 0.686 | +0.048 | +0.034 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 2.732 | 2.65 | +0.040 | +0.057 | ✓ |
| Agresif alım-satım (yön) | 0.016 | 0.014 | +0.037 | +0.010 | ✗ |
| ATR % | 0.638 | 0.649 | -0.033 | -0.002 | ✗ |
| Hacim (yön) | 0.19 | 0.182 | +0.028 | +0.009 | ✗ |
| Saat (UTC) | 11.414 | 11.547 | -0.019 | -0.036 | ✓ |
| Trend (yön) | 0.768 | 0.774 | -0.018 | +0.008 | ✗ |
| Üst trend (yön) | 0.657 | 0.663 | -0.011 | +0.009 | ✗ |
| RSI (yön, 50 merkez) | 9.293 | 9.226 | +0.008 | +0.036 | ✓ |
| Dip-tepe konumu (yön) | 0.731 | 0.73 | +0.006 | +0.060 | ✓ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Trend (yön) ≤ 0.17 VE ATR % ≥ 0.53 VE Saat (UTC) ≥ 9.00 | 0.105 (8322) | 0.148 / 0.074 | -0.046 (3790) |
| Trend (yön) ≤ 0.17 VE RSI (yön, 50 merkez) ≥ 10.49 VE ATR % ≥ 0.31 | 0.091 (6639) | 0.041 / 0.139 | -0.182 (3093) |
| Trend (yön) ≤ 0.17 VE ATR % ≥ 0.59 | 0.033 (10365) | 0.071 / 0.003 | -0.049 (4921) |

## 5. 15m (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %38.9 (eğitim) / %40.7 (test); ort. net R -0.166 / -0.088

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| VWAP bileşeni (yön) | 0.703 | 0.685 | +0.050 | +0.047 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 2.744 | 2.646 | +0.047 | +0.065 | ✓ |
| ATR % | 0.633 | 0.648 | -0.045 | +0.023 | ✗ |
| Saat (UTC) | 11.294 | 11.516 | -0.032 | -0.058 | ✓ |
| Hacim (yön) | 0.193 | 0.186 | +0.027 | +0.032 | ✓ |
| Agresif alım-satım (yön) | 0.016 | 0.015 | +0.025 | +0.026 | ✗ |
| Momentum (yön) | 0.251 | 0.259 | -0.018 | +0.048 | ✗ |
| BTC 1s yönü (yön) | 0.205 | 0.223 | -0.018 | +0.080 | ✗ |
| Trend (yön) | 0.772 | 0.776 | -0.011 | +0.005 | ✗ |
| Z-Score (yön) | 0.898 | 0.908 | -0.010 | +0.063 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|

## 5. 1h (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %42.5 (eğitim) / %41.4 (test); ort. net R 0.036 / -0.017

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Dip-tepe konumu (yön) | 0.737 | 0.715 | +0.122 | +0.075 | ✓ |
| Üst trend (yön) | 0.709 | 0.651 | +0.111 | -0.016 | ✗ |
| ATR % | 1.297 | 1.353 | -0.095 | +0.028 | ✗ |
| Trend (yön) | 0.789 | 0.756 | +0.086 | +0.018 | ✗ |
| Agresif alım-satım (yön) | 0.014 | 0.011 | +0.069 | +0.049 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 1.105 | 1.036 | +0.061 | +0.069 | ✓ |
| Hacim (yön) | 0.202 | 0.188 | +0.060 | +0.062 | ✓ |
| VWAP bileşeni (yön) | 0.415 | 0.392 | +0.060 | +0.063 | ✓ |
| RVOL | 1.057 | 1.15 | -0.059 | +0.013 | ✗ |
| Saat (UTC) | 11.385 | 11.541 | -0.023 | -0.038 | ✓ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Dip-tepe konumu (yön) ≥ 0.80 | 0.153 (20943) | 0.06 / 0.233 | -0.008 (9924) |
| Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE VWAP bileşeni (yön) ≤ 0.58 | 0.461 (1860) | 0.232 / 0.622 | 0.062 (969) |
| Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE VWAP'tan uzaklık ATR (yön) ≤ 1.33 | 0.461 (1860) | 0.232 / 0.622 | 0.062 (969) |
| Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE Trend (yön) ≥ 0.73 | 0.472 (1685) | 0.226 / 0.647 | 0.111 (902) |
| Dip-tepe konumu (yön) ≥ 0.84 VE RSI (yön, 50 merkez) ≤ 10.86 VE Momentum (yön) ≤ 0.55 | 0.448 (1800) | 0.192 / 0.625 | 0.04 (884) |

## 5. 1h (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %40.8 (eğitim) / %38.0 (test); ort. net R -0.015 / -0.104

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.698 | 0.646 | +0.099 | +0.006 | ✗ |
| Trend (yön) | 0.784 | 0.755 | +0.077 | +0.024 | ✗ |
| ATR % | 1.314 | 1.352 | -0.063 | +0.076 | ✗ |
| RVOL | 1.122 | 1.207 | -0.047 | -0.003 | ✗ |
| VWAP bileşeni (yön) | 0.397 | 0.413 | -0.041 | +0.012 | ✗ |
| Z-Score (yön) | 0.983 | 1.023 | -0.041 | +0.040 | ✗ |
| RSI (yön, 50 merkez) | 9.853 | 10.178 | -0.041 | +0.019 | ✗ |
| Agresif alım-satım (yön) | 0.013 | 0.012 | +0.030 | -0.013 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 1.062 | 1.092 | -0.027 | +0.018 | ✗ |
| Dip-tepe konumu (yön) | 0.727 | 0.722 | +0.025 | +0.019 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Dip-tepe konumu (yön) ≥ 0.89 VE RSI (yön, 50 merkez) ≤ 16.43 VE Üst trend (yön) ≥ 1.00 | 0.47 (1484) | 0.044 / 0.696 | -0.011 (828) |
| Dip-tepe konumu (yön) ≥ 0.89 VE RSI (yön, 50 merkez) ≤ 16.43 VE Trend (yön) ≥ 1.00 | 0.471 (1477) | 0.046 / 0.697 | -0.013 (819) |
| Dip-tepe konumu (yön) ≥ 0.89 VE VWAP bileşeni (yön) ≤ 0.68 VE Hacim (yön) ≥ 0.07 | 0.44 (1222) | 0.278 / 0.546 | -0.047 (663) |
| Dip-tepe konumu (yön) ≥ 0.89 VE VWAP'tan uzaklık ATR (yön) ≤ 1.65 VE Hacim (yön) ≥ 0.07 | 0.44 (1222) | 0.278 / 0.546 | -0.047 (663) |
| Dip-tepe konumu (yön) ≥ 0.89 VE RSI (yön, 50 merkez) ≤ 13.44 VE Momentum (yön) ≤ 0.86 | 0.449 (1131) | 0.197 / 0.601 | 0.07 (610) |

IC (bilgi katsayısı): gösterge puanı ile sonraki getiri arasındaki sıralama korelasyonu. Piyasada 0.02–0.05 bile anlamlıdır; negatif ise gösterge ters çalışıyor demektir.
Geçmiş performans geleceği garanti etmez.