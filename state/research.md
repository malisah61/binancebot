# V5 Araştırma Raporu — 21.12.2026 09:13 UTC

40 coin · değerlendirme 22.09.2026'dan bugüne (90 gün) · eğitim/TEST ayrımı 24.11.2026

## 1. Mevcut model: kaldıraçlı işlem sonuçları (tüm dönem)

| Periyot | Kaldıraç | İşlem | Kazanma | Ort. ROE | PF | Ort. R | Likidasyon | 100$ marjla net | Maks. DD |
|---|---|---|---|---|---|---|---|---|---|
| 15m | 5x | 29358 | %50.0 | %-0.44 | 0.86 | 0.007 | 1 | -12962.0$ | 13260.0$ |
| 15m | 10x | 29361 | %50.0 | %-0.88 | 0.86 | 0.007 | 20 | -25908.0$ | 26497.0$ |
| 30m | 5x | 14557 | %49.8 | %-0.46 | 0.9 | 0.002 | 1 | -6767.0$ | 8224.0$ |
| 30m | 10x | 14567 | %49.8 | %-0.94 | 0.9 | 0.002 | 36 | -13759.0$ | 16812.0$ |
| 1h | 5x | 7183 | %49.8 | %-0.47 | 0.93 | 0.006 | 0 | -3346.0$ | 4569.0$ |
| 1h | 10x | 7197 | %49.7 | %-0.93 | 0.93 | 0.007 | 53 | -6691.0$ | 9095.0$ |
| 4h | 5x | 1827 | %51.7 | %0.57 | 1.04 | 0.047 | 11 | 1047.0$ | 2395.0$ |
| 4h | 10x | 1838 | %51.5 | %1.63 | 1.07 | 0.054 | 68 | 2997.0$ | 4805.0$ |

PF = kâr faktörü (toplam kazanç / toplam kayıp, 1 üstü kârlı). R = risk birimi (stop mesafesi).

## 2. Göstergelerin doğruluğu (TEST dönemi)

### 15m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | 0.003 | %50.0 | %47.6 | %52.1 | %51.0 (6931) | %49.5 (455) |
| Momentum | -0.021 | %47.7 | %45.6 | %50.0 | %50.0 (5972) | %49.2 (905) |
| Open Interest | -0.013 | %49.5 | %48.9 | %51.0 | %51.1 (2917) | %50.6 (344) |
| Hacim | -0.021 | %48.2 | %46.7 | %49.1 | %49.6 (4560) | %53.4 (729) |
| Funding+L/S | 0.007 | %50.1 | %49.6 | %62.5 | %51.3 (2509) | %49.4 (2462) |
| FVG+Likidite avı | 0.008 | %49.8 | %47.9 | %51.8 | %49.8 (3168) | %52.3 (2766) |
| VWAP | 0.029 | %50.2 | %48.0 | %52.1 | %50.9 (7546) | %48.5 (423) |

Ham göstergeler (IC, büyükten küçüğe): Bollinger sıkışma -0.046, RVOL +0.038, MACD yönü -0.034, OI rejimi +0.030, FVG +0.026, OBV yönü -0.018, OI değişimi -0.016, Z-Score -0.014, VWAP üstü/altı +0.012, Fiyat>EMA200 -0.012

### 30m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.009 | %49.8 | %46.7 | %52.3 | %51.5 (3276) | %48.9 (360) |
| Momentum | 0.007 | %48.9 | %45.8 | %52.3 | %52.0 (3141) | %50.2 (317) |
| Open Interest | 0.006 | %48.7 | %48.6 | %48.7 | %52.2 (1926) | %43.1 (248) |
| Hacim | 0.027 | %51.6 | %52.2 | %51.3 | %53.9 (2215) | %52.5 (263) |
| Funding+L/S | 0.012 | %51.3 | %50.8 | %62.5 | %52.3 (1270) | %50.3 (1215) |
| FVG+Likidite avı | -0.014 | %48.1 | %48.0 | %48.2 | %52.6 (1519) | %54.2 (1469) |
| VWAP | 0.038 | %51.4 | %49.1 | %53.3 | %52.5 (3621) | %51.1 (180) |

Ham göstergeler (IC, büyükten küçüğe): RVOL +0.058, OBV yönü +0.047, MACD yönü +0.030, Likidite avı -0.029, EMA dizilimi -0.029, VWAP üstü/altı +0.027, FVG +0.027, RSI +0.024, Fiyat>EMA200 -0.022, Z-Score +0.021

### 1h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.062 | %46.4 | %41.7 | %49.5 | %49.9 (1576) | %58.1 (236) |
| Momentum | 0.03 | %50.6 | %47.8 | %53.5 | %52.4 (1611) | %47.9 (121) |
| Open Interest | 0.034 | %49.7 | %47.8 | %52.7 | %52.5 (1206) | %51.1 (131) |
| Hacim | -0.024 | %47.0 | %44.6 | %48.3 | %53.7 (1065) | %54.2 (83) |
| Funding+L/S | 0.01 | %51.7 | %50.5 | %78.9 | %51.8 (616) | %51.6 (612) |
| FVG+Likidite avı | 0.007 | %51.0 | %48.1 | %54.4 | %50.9 (717) | %54.1 (767) |
| VWAP | 0.015 | %50.2 | %46.7 | %53.0 | %52.5 (1654) | %47.2 (142) |

Ham göstergeler (IC, büyükten küçüğe): EMA dizilimi -0.074, Üst periyot trendi -0.073, Funding +0.069, MACD yönü +0.049, Bollinger sıkışma +0.039, RVOL +0.038, Fiyat>EMA200 -0.038, Global L/S -0.029, OI değişimi +0.026, OBV yönü -0.025

### 4h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.066 | %49.9 | %46.2 | %50.4 | %51.8 (390) | %40.6 (106) |
| Momentum | -0.085 | %43.5 | %42.9 | %44.2 | %47.9 (447) | %47.4 (19) |
| Open Interest | -0.039 | %46.9 | %44.8 | %49.2 | %48.3 (422) | %55.3 (38) |
| Hacim | -0.085 | %44.3 | %47.1 | %43.5 | %47.5 (263) | %53.8 (26) |
| Funding+L/S | 0.023 | %53.2 | %51.5 | %92.5 | %50.7 (148) | %51.5 (165) |
| FVG+Likidite avı | 0.003 | %55.3 | %55.2 | %55.5 | %47.8 (224) | %45.9 (159) |
| VWAP | -0.149 | %39.6 | %39.2 | %39.8 | %44.6 (408) | %66.7 (45) |

Ham göstergeler (IC, büyükten küçüğe): VWAP üstü/altı -0.143, RSI -0.122, Z-Score -0.119, MACD yönü -0.100, Taker alım -0.089, Bollinger sıkışma -0.078, RVOL -0.073, FVG -0.061, OI değişimi -0.056, Global L/S -0.050

## 3. Öğrenme: yeni ağırlıklar (eğitimde bulundu, TEST'te sınandı)

| Periyot | Yöntem | Eşik | Mevcut model TEST ort. R / kazanma | Yeni model TEST ort. R / kazanma | Karar |
|---|---|---|---|---|---|
| 15m | IC± | 55/45 | 0.016 / %50.3 (8840) | -0.024 / %49.0 (9259) | ❌ mevcut kalır |
| 30m | IC± | 70/30 | 0.034 / %51.4 (4358) | -0.075 / %45.6 (4075) | ❌ mevcut kalır |
| 1h | IC+ | 66/34 | 0.029 / %51.2 (2146) | -0.064 / %45.1 (1803) | ❌ mevcut kalır |
| 4h | IC+ | 66/34 | 0.002 / %48.9 (556) | 0.049 / %53.4 (472) | ✅ benimsendi |

Ağırlıklar:
- 15m: Trend -35.8, Momentum -10.5, Open Interest -5.7, Hacim -11.0, Funding+L/S -5.3, FVG+Likidite avı -7.5, VWAP -24.2
- 30m: Trend -25.9, Momentum -14.1, Open Interest -11.0, Hacim -23.1, Funding+L/S -4.3, FVG+Likidite avı -1.9, VWAP -19.7
- 1h: FVG+Likidite avı 100.0
- 4h: Trend 7.1, FVG+Likidite avı 92.9

## 4. Strateji yarışması (yalnız canlı botun da görebildiği veriler; eğitimde seçildi, TEST'te sınandı)

### 15m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 2979 işlem, kazanma %51.9, ort R 0.046, PF 0.98

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Ortalamaya dönüş (|Z|≥3.0, RSI 30/70, likidite avı şart), SL1.0/TP1.5-2.5 | 0.1 (278) | 0.03 | %40.0 (125) | 0.82 | %-0.71 | %-1.42 | 0 |
| 2 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75, likidite avı şart), SL1.0/TP1.5-2.5 | 0.102 (145) | 0.007 | %39.2 (74) | 0.81 | %-0.79 | %-1.59 | 0 |
| 3 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.027 (1576) | -0.138 | %34.1 (616) | 0.7 | %-1.59 | %-3.29 | 4 |
| 4 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.0R / 2.0R) | 0.026 (1665) | -0.119 | %44.4 (647) | 0.71 | %-1.32 | %-2.66 | 4 |
| 5 | Likidite avı tersine dönüş +üst trende karşı, SL2.0/TP1.0-2.0 | 0.013 (6258) | -0.05 | %62.3 (2838) | 0.67 | %-1.3 | %-2.83 | 17 |

### 30m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 1477 işlem, kazanma %53.4, ort R 0.076, PF 1.02

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.072 (1107) | -0.092 | %35.9 (429) | 0.89 | %-0.73 | %-1.36 | 4 |
| 2 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %70'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.062 (1375) | 0.035 | %40.9 (572) | 1.04 | %0.23 | %0.18 | 6 |
| 3 | Likidite avı tersine dönüş +üst trende karşı, SL1.0/TP1.5-2.5 | 0.039 (3465) | -0.071 | %37.1 (1675) | 0.71 | %-1.4 | %-2.78 | 3 |
| 4 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75), SL1.0/TP1.5-2.5 | 0.139 (260) | -0.021 | %37.9 (95) | 1.09 | %0.56 | %1.12 | 0 |
| 5 | Geri çekilmede limit giriş (skor ≥58 / ≤42, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.064 (1197) | -0.066 | %36.9 (471) | 0.9 | %-0.7 | %-1.14 | 6 |

### 1h — 217 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 750 işlem, kazanma %51.6, ort R 0.034, PF 1.08

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Trend (yön) ≥ 1.00 VE FVG+Likidite (yön) ≥ 0.30 VE RVOL ≤ 0.60), SL1.0/TP1.5-2.5 | 0.268 (960) | 0.174 | %46.0 (387) | 1.27 | %1.55 | %3.11 | 0 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Üst trend (yön) ≥ 1.00 VE Dip-tepe konumu (yön) ≥ 0.88 VE RVOL ≤ 0.93), SL1.0/TP1.5-2.5 | 0.264 (696) | 0.357 | %52.0 (352) | 1.48 | %2.32 | %4.67 | 1 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Trend (yön) ≥ 1.00), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.344 (287) | -0.055 | %37.7 (154) | 0.99 | %-0.06 | %-0.15 | 1 |
| 4 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE Saat (UTC) ≥ 14.00 VE Trend (yön) ≥ 1.00), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.344 (287) | -0.055 | %37.7 (154) | 0.99 | %-0.06 | %-0.15 | 1 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Üst trend (yön) ≥ 1.00), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.312 (327) | -0.04 | %38.0 (179) | 1.04 | %0.23 | %0.45 | 1 |

### 4h — 189 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 187 işlem, kazanma %51.3, ort R 0.033, PF 1.21

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Likidite avı tersine dönüş +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.321 (195) | 0.335 | %54.3 (105) | 1.67 | %5.93 | %5.84 | 6 |
| 2 | Likidite avı tersine dönüş +üst trend yönünde, SL1.5/TP1.5-3.0 | 0.323 (181) | 0.216 | %59.6 (99) | 1.48 | %5.56 | %5.53 | 8 |
| 3 | Trend takibi (skor ≥58 / ≤42, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.171 (560) | 0.025 | %39.4 (216) | 1.1 | %1.21 | %1.27 | 5 |
| 4 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.173 (541) | 0.045 | %40.0 (205) | 1.2 | %2.16 | %2.92 | 4 |
| 5 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR), SL1.0/TP1.5-2.5 | 0.168 (542) | 0.048 | %40.3 (206) | 1.2 | %2.2 | %3.01 | 4 |


## 5. 15m (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %38.9 (eğitim) / %42.4 (test); ort. net R -0.165 / -0.044

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Agresif alım-satım (yön) | 0.017 | 0.015 | +0.035 | -0.012 | ✗ |
| Hacim (yön) | 0.192 | 0.183 | +0.032 | -0.028 | ✗ |
| BTC 1s yönü (yön) | 0.179 | 0.204 | -0.026 | +0.041 | ✗ |
| Trend (yön) | 0.762 | 0.771 | -0.025 | +0.006 | ✗ |
| Saat (UTC) | 11.425 | 11.574 | -0.021 | -0.035 | ✓ |
| VWAP bileşeni (yön) | 0.682 | 0.676 | +0.017 | +0.080 | ✓ |
| Üst trend (yön) | 0.652 | 0.66 | -0.015 | -0.010 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 2.566 | 2.539 | +0.014 | +0.072 | ✓ |
| ATR % | 0.723 | 0.728 | -0.011 | +0.008 | ✗ |
| Z-Score (yön) | 0.863 | 0.872 | -0.010 | +0.006 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|

## 5. 15m (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %38.8 (eğitim) / %40.5 (test); ort. net R -0.168 / -0.085

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Hacim (yön) | 0.196 | 0.187 | +0.031 | -0.025 | ✗ |
| Trend (yön) | 0.763 | 0.774 | -0.030 | +0.019 | ✗ |
| Agresif alım-satım (yön) | 0.017 | 0.016 | +0.027 | -0.016 | ✗ |
| BTC 1s yönü (yön) | 0.195 | 0.222 | -0.027 | +0.019 | ✗ |
| RSI (yön, 50 merkez) | 9.151 | 9.291 | -0.018 | +0.052 | ✗ |
| Üst trend (yön) | 0.654 | 0.663 | -0.018 | +0.009 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 2.578 | 2.549 | +0.014 | +0.095 | ✓ |
| Momentum (yön) | 0.256 | 0.262 | -0.013 | -0.020 | ✗ |
| VWAP bileşeni (yön) | 0.682 | 0.677 | +0.013 | +0.099 | ✓ |
| Likidite avı (yön) | -0.218 | -0.225 | +0.012 | -0.025 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|

## 5. 1h (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %40.9 (eğitim) / %41.5 (test); ort. net R -0.022 / 0.005

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.712 | 0.649 | +0.120 | +0.064 | ✓ |
| Trend (yön) | 0.788 | 0.751 | +0.097 | +0.050 | ✓ |
| Dip-tepe konumu (yön) | 0.724 | 0.715 | +0.053 | +0.152 | ✓ |
| RVOL | 1.061 | 1.121 | -0.051 | -0.002 | ✗ |
| ATR % | 1.48 | 1.52 | -0.045 | -0.033 | ✓ |
| FVG+Likidite (yön) | -0.002 | -0.019 | +0.044 | -0.010 | ✗ |
| Hacim (yön) | 0.195 | 0.186 | +0.036 | +0.059 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 1.031 | 0.999 | +0.029 | +0.087 | ✓ |
| VWAP bileşeni (yön) | 0.393 | 0.382 | +0.028 | +0.100 | ✓ |
| BTC 1s yönü (yön) | 0.241 | 0.265 | -0.025 | -0.022 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Trend (yön) ≥ 1.00 VE FVG+Likidite (yön) ≥ 0.30 | 0.184 (12498) | 0.053 / 0.285 | 0.124 (4531) |
| Üst trend (yön) ≥ 1.00 VE FVG+Likidite (yön) ≥ 0.30 | 0.175 (13265) | 0.045 / 0.277 | 0.125 (4874) |
| Trend (yön) ≥ 1.00 VE FVG+Likidite (yön) ≥ 0.30 VE RVOL ≤ 0.60 | 0.306 (3797) | 0.187 / 0.394 | 0.157 (1335) |
| Üst trend (yön) ≥ 1.00 VE Dip-tepe konumu (yön) ≥ 0.88 VE RVOL ≤ 0.93 | 0.313 (2638) | 0.19 / 0.395 | 0.402 (1674) |
| Dip-tepe konumu (yön) ≥ 0.88 VE BTC 1s yönü (yön) ≤ -1.00 VE Trend (yön) ≥ 1.00 | 0.362 (1582) | 0.188 / 0.509 | 0.398 (926) |

## 5. 1h (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %40.5 (eğitim) / %39.1 (test); ort. net R -0.04 / -0.059

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.696 | 0.643 | +0.100 | +0.047 | ✓ |
| Trend (yön) | 0.779 | 0.748 | +0.079 | +0.023 | ✗ |
| Z-Score (yön) | 0.968 | 1.017 | -0.052 | +0.098 | ✗ |
| RVOL | 1.111 | 1.175 | -0.049 | -0.019 | ✗ |
| VWAP bileşeni (yön) | 0.386 | 0.404 | -0.048 | +0.054 | ✗ |
| Saat (UTC) | 11.719 | 11.404 | +0.046 | -0.074 | ✗ |
| Momentum (yön) | 0.294 | 0.31 | -0.038 | +0.102 | ✗ |
| FVG+Likidite (yön) | -0.01 | -0.024 | +0.037 | -0.013 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 1.017 | 1.055 | -0.035 | +0.044 | ✗ |
| RSI (yön, 50 merkez) | 9.708 | 9.913 | -0.027 | +0.036 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Trend (yön) ≥ 1.00 | 0.31 (1209) | 0.012 / 0.497 | -0.21 (462) |
| VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE Saat (UTC) ≥ 14.00 VE Trend (yön) ≥ 1.00 | 0.31 (1209) | 0.012 / 0.497 | -0.21 (462) |
| VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 14.00 VE Üst trend (yön) ≥ 1.00 | 0.277 (1400) | 0.009 / 0.451 | -0.231 (550) |
| VWAP'tan uzaklık ATR (yön) ≤ -0.28 VE Saat (UTC) ≥ 14.00 VE Üst trend (yön) ≥ 1.00 | 0.277 (1400) | 0.009 / 0.451 | -0.231 (550) |
| VWAP bileşeni (yön) ≤ -0.14 VE Saat (UTC) ≥ 16.00 | 0.237 (1206) | 0.038 / 0.37 | -0.256 (537) |

IC (bilgi katsayısı): gösterge puanı ile sonraki getiri arasındaki sıralama korelasyonu. Piyasada 0.02–0.05 bile anlamlıdır; negatif ise gösterge ters çalışıyor demektir.
Geçmiş performans geleceği garanti etmez.