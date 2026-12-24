# V5 Araştırma Raporu — 24.12.2026 09:00 UTC

40 coin · değerlendirme 25.09.2026'dan bugüne (90 gün) · eğitim/TEST ayrımı 27.11.2026

## 1. Mevcut model: kaldıraçlı işlem sonuçları (tüm dönem)

| Periyot | Kaldıraç | İşlem | Kazanma | Ort. ROE | PF | Ort. R | Likidasyon | 100$ marjla net | Maks. DD |
|---|---|---|---|---|---|---|---|---|---|
| 15m | 5x | 29377 | %49.9 | %-0.43 | 0.86 | 0.013 | 0 | -12725.0$ | 12870.0$ |
| 15m | 10x | 29381 | %49.9 | %-0.87 | 0.86 | 0.013 | 10 | -25592.0$ | 25883.0$ |
| 30m | 5x | 14487 | %49.7 | %-0.54 | 0.88 | 0.005 | 0 | -7808.0$ | 8703.0$ |
| 30m | 10x | 14495 | %49.7 | %-1.08 | 0.88 | 0.005 | 22 | -15645.0$ | 17335.0$ |
| 1h | 5x | 7183 | %49.7 | %-0.56 | 0.91 | 0.005 | 0 | -4053.0$ | 4795.0$ |
| 1h | 10x | 7195 | %49.6 | %-1.2 | 0.91 | 0.005 | 36 | -8649.0$ | 10052.0$ |
| 4h | 5x | 1800 | %51.4 | %-0.13 | 0.99 | 0.032 | 6 | -242.0$ | 2277.0$ |
| 4h | 10x | 1806 | %51.4 | %0.42 | 1.02 | 0.039 | 48 | 752.0$ | 4160.0$ |

PF = kâr faktörü (toplam kazanç / toplam kayıp, 1 üstü kârlı). R = risk birimi (stop mesafesi).

## 2. Göstergelerin doğruluğu (TEST dönemi)

### 15m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.014 | %49.6 | %46.0 | %52.2 | %49.9 (7030) | %50.0 (494) |
| Momentum | -0.023 | %47.5 | %44.9 | %50.2 | %49.5 (6040) | %47.1 (927) |
| Open Interest | -0.021 | %46.9 | %45.1 | %51.9 | %51.4 (2836) | %50.0 (328) |
| Hacim | -0.037 | %48.0 | %45.1 | %49.7 | %50.6 (4660) | %51.5 (736) |
| Funding+L/S | -0.003 | %47.2 | %46.9 | %59.3 | %49.8 (2478) | %51.0 (2587) |
| FVG+Likidite avı | 0.016 | %50.4 | %47.1 | %54.2 | %50.7 (3176) | %51.6 (2729) |
| VWAP | 0.005 | %49.9 | %46.3 | %52.4 | %50.7 (7525) | %52.0 (408) |

Ham göstergeler (IC, büyükten küçüğe): OBV yönü -0.045, MACD yönü -0.041, Z-Score -0.034, Bollinger sıkışma -0.031, RSI -0.030, Fiyat>EMA200 -0.028, OI değişimi -0.022, RVOL +0.022, OI rejimi +0.017, Funding -0.015

### 30m

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.029 | %49.7 | %44.6 | %53.1 | %51.0 (3313) | %48.1 (370) |
| Momentum | -0.017 | %48.0 | %43.7 | %52.5 | %51.4 (3173) | %49.0 (314) |
| Open Interest | -0.027 | %46.2 | %44.4 | %49.6 | %51.3 (1941) | %39.2 (245) |
| Hacim | -0.001 | %50.9 | %46.8 | %52.9 | %52.6 (2247) | %47.7 (256) |
| Funding+L/S | -0.006 | %46.5 | %46.3 | %56.1 | %47.8 (1279) | %53.1 (1272) |
| FVG+Likidite avı | -0.013 | %48.2 | %45.2 | %51.7 | %52.3 (1546) | %53.4 (1440) |
| VWAP | 0.011 | %50.8 | %46.5 | %53.8 | %51.2 (3638) | %56.0 (184) |

Ham göstergeler (IC, büyükten küçüğe): Fiyat>EMA200 -0.049, EMA dizilimi -0.039, Üst periyot trendi -0.038, RVOL +0.037, Bollinger sıkışma +0.033, OI değişimi -0.032, OBV yönü +0.021, Likidite avı -0.021, Taker alım -0.019, OI rejimi +0.017

### 1h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.084 | %46.0 | %36.5 | %51.3 | %49.8 (1573) | %54.7 (256) |
| Momentum | 0.039 | %51.0 | %45.2 | %57.0 | %52.0 (1673) | %39.1 (115) |
| Open Interest | 0.018 | %47.8 | %42.3 | %55.4 | %51.4 (1215) | %51.4 (138) |
| Hacim | -0.004 | %50.5 | %39.7 | %55.1 | %55.0 (1071) | %44.8 (87) |
| Funding+L/S | -0.017 | %44.6 | %44.1 | %64.5 | %46.8 (613) | %53.6 (647) |
| FVG+Likidite avı | -0.013 | %49.2 | %43.2 | %57.6 | %48.4 (731) | %55.5 (731) |
| VWAP | 0.014 | %50.7 | %42.8 | %56.1 | %51.3 (1682) | %51.7 (149) |

Ham göstergeler (IC, büyükten küçüğe): EMA dizilimi -0.100, Üst periyot trendi -0.099, Fiyat>EMA200 -0.090, MACD yönü +0.074, Funding +0.071, Z-Score +0.027, Taker alım -0.018, RVOL -0.016, VWAP üstü/altı +0.013, OI rejimi -0.012

### 4h

| Bileşen | IC | İsabet | ↑ dediğinde yükseldi | ↓ dediğinde düştü | İşlemde aynı yöndeyken kazanma | Ters yöndeyken kazanma |
|---|---|---|---|---|---|---|
| Trend | -0.132 | %50.5 | %33.1 | %53.3 | %49.7 (366) | %37.8 (90) |
| Momentum | -0.065 | %44.8 | %37.7 | %51.8 | %46.3 (428) | %62.5 (24) |
| Open Interest | -0.032 | %47.7 | %39.9 | %54.5 | %46.7 (409) | %41.7 (24) |
| Hacim | -0.1 | %44.1 | %34.0 | %46.2 | %45.8 (253) | %44.4 (18) |
| Funding+L/S | -0.009 | %44.1 | %43.6 | %62.5 | %44.4 (133) | %50.5 (182) |
| FVG+Likidite avı | -0.005 | %54.3 | %49.6 | %60.4 | %50.2 (207) | %40.4 (151) |
| VWAP | -0.147 | %40.6 | %33.7 | %45.3 | %42.6 (394) | %59.6 (52) |

Ham göstergeler (IC, büyükten küçüğe): RSI -0.151, VWAP üstü/altı -0.130, Z-Score -0.119, Üst periyot trendi -0.096, FVG -0.095, MACD yönü -0.088, EMA dizilimi -0.086, OBV yönü -0.069, Likidite avı +0.069, OI değişimi -0.066

## 3. Öğrenme: yeni ağırlıklar (eğitimde bulundu, TEST'te sınandı)

| Periyot | Yöntem | Eşik | Mevcut model TEST ort. R / kazanma | Yeni model TEST ort. R / kazanma | Karar |
|---|---|---|---|---|---|
| 15m | IC± | 55/45 | 0.025 / %49.8 (8922) | -0.026 / %47.7 (9466) | ❌ mevcut kalır |
| 30m | IC± | 66/34 | 0.027 / %50.9 (4393) | -0.047 / %46.8 (4327) | ❌ mevcut kalır |
| 1h | IC+ | 66/34 | 0.007 / %50.6 (2180) | -0.07 / %44.8 (1755) | ❌ mevcut kalır |
| 4h | mevcut | 58/42 | -0.044 / %47.8 (540) | -0.085 / %45.6 (583) | ❌ mevcut kalır |

Ağırlıklar:
- 15m: Trend -36.0, Momentum -12.0, Open Interest -7.1, Hacim -12.4, Funding+L/S -7.7, FVG+Likidite avı -5.7, VWAP -19.2
- 30m: Trend -25.9, Momentum -13.6, Open Interest -11.8, Hacim -24.5, Funding+L/S -7.0, FVG+Likidite avı -2.6, VWAP -14.7
- 1h: FVG+Likidite avı 100.0
- 4h: Trend 20, Momentum 18, Open Interest 15, Hacim 10, Funding+L/S 10, FVG+Likidite avı 10, VWAP 5

## 4. Strateji yarışması (yalnız canlı botun da görebildiği veriler; eğitimde seçildi, TEST'te sınandı)

### 15m — 209 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 2931 işlem, kazanma %52.5, ort R 0.072, PF 0.99

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Trend (yön) ≤ 0.17 VE RSI (yön, 50 merkez) ≥ 10.26 VE ATR % ≥ 0.31), SL1.0/TP1.5-2.5 | 0.085 (2513) | 0.048 | %41.5 (1151) | 0.89 | %-0.32 | %-0.64 | 0 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Z-Score (yön) ≤ -0.48 VE Saat (UTC) ≤ 7.00 VE Üst trend (yön) ≥ 1.00), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.117 (1094) | 0.141 | %45.6 (412) | 1.12 | %0.31 | %0.62 | 0 |
| 3 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75, likidite avı şart), SL1.0/TP1.5-2.5 | 0.285 (150) | 0.087 | %43.5 (69) | 1.0 | %-0.0 | %-0.01 | 0 |
| 4 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.066 (1558) | -0.111 | %36.5 (575) | 0.79 | %-1.0 | %-1.93 | 1 |
| 5 | Ortalamaya dönüş (|Z|≥3.0, RSI 30/70, likidite avı şart), SL1.0/TP1.5-2.5 | 0.153 (289) | -0.078 | %37.9 (116) | 0.76 | %-0.86 | %-1.71 | 0 |

### 30m — 207 strateji denendi · ❌ hiçbiri yeterince iyi değil, mevcut kalır

Mevcut (trend, filtresiz) TEST: 1481 işlem, kazanma %52.7, ort R 0.064, PF 0.99

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.133 (721) | -0.078 | %37.3 (287) | 0.91 | %-0.55 | %-1.06 | 1 |
| 2 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 0.5 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.124 (696) | -0.091 | %37.0 (281) | 0.89 | %-0.72 | %-1.4 | 1 |
| 3 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, fiyatın 1.0 ATR gerisine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) | 0.125 (533) | -0.04 | %39.6 (225) | 0.96 | %-0.18 | %-0.34 | 1 |
| 4 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, 0.382 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.093 (806) | -0.065 | %35.9 (323) | 0.96 | %-0.3 | %-0.44 | 3 |
| 5 | Geri çekilmede limit giriş (skor ≥66 / ≤34, dip-tepe aralığının en fazla %50'inde, 0.5 Fibonacci geri çekilmesine limit emir, 6 mum geçerli, stop son 12 mumun dibinin/tepesinin ötesi, hedef 1.5R / 3.0R) +üst trend yönünde | 0.093 (806) | -0.065 | %35.9 (323) | 0.96 | %-0.3 | %-0.44 | 3 |

### 1h — 217 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 750 işlem, kazanma %49.7, ort R -0.001, PF 0.96

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.88 VE VWAP bileşeni (yön) ≤ 0.66 VE ATR % ≤ 1.66), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.27 (428) | 0.208 | %45.4 (218) | 1.28 | %0.89 | %1.78 | 0 |
| 2 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.88 VE VWAP'tan uzaklık ATR (yön) ≤ 1.59 VE ATR % ≤ 1.66), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.27 (428) | 0.208 | %45.4 (218) | 1.28 | %0.89 | %1.78 | 0 |
| 3 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.88 VE RSI (yön, 50 merkez) ≤ 13.12 VE Momentum (yön) ≤ 0.86), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.268 (432) | 0.126 | %44.4 (243) | 0.97 | %-0.14 | %-0.28 | 1 |
| 4 | Ortalamaya dönüş (|Z|≥3.0, RSI 25/75), SL1.5/TP1.5-3.0 | 0.44 (133) | -0.132 | %40.5 (74) | 0.45 | %-7.23 | %-14.39 | 3 |
| 5 | Kazanan ortak noktaları kuralı (skor ≥55 / ≤45 VE Dip-tepe konumu (yön) ≥ 0.88 VE RSI (yön, 50 merkez) ≤ 13.12 VE Agresif alım-satım (yön) ≤ 0.04), fiyatın 0.5 ATR gerisine limit emirle giriş (6 mum geçerli), SL1.0/TP1.5-2.5 | 0.219 (471) | 0.099 | %42.8 (264) | 0.92 | %-0.4 | %-0.79 | 1 |

### 4h — 181 strateji denendi · ✅ kazanan benimsendi

Mevcut (trend, filtresiz) TEST: 181 işlem, kazanma %55.2, ort R 0.117, PF 1.18

| # | Strateji | Eğitim ort R (n) | TEST ort R | TEST kazanma | TEST PF | 5x ort ROE | 10x ort ROE | 10x likidasyon |
|---|---|---|---|---|---|---|---|---|
| 1 | Trend takibi (skor ≥58 / ≤42) +üst trend yönünde +BTC trendi aynı yönde, SL1.0/TP1.5-2.5 | 0.22 (484) | 0.238 | %49.7 (165) | 1.23 | %2.28 | %4.56 | 0 |
| 2 | Trend takibi (skor ≥66 / ≤34) +üst trend yönünde +FVG/likidite aynı yönde +BTC trendi aynı yönde, SL1.5/TP1.5-3.0 | 0.241 (403) | 0.002 | %49.3 (144) | 0.93 | %-0.98 | %-0.95 | 6 |
| 3 | Trend takibi (skor ≥66 / ≤34, VWAP'tan ≤1.0 ATR) +üst trend yönünde, SL1.0/TP1.5-2.5 | 0.208 (534) | 0.14 | %43.6 (188) | 1.24 | %2.33 | %4.23 | 1 |
| 4 | Trend takibi (skor ≥58 / ≤42) +üst trend yönünde +FVG/likidite aynı yönde +BTC trendi aynı yönde, SL1.0/TP1.5-2.5 | 0.219 (480) | 0.174 | %46.2 (158) | 1.22 | %2.33 | %5.34 | 2 |
| 5 | Trend takibi (skor ≥58 / ≤42) +BTC trendi aynı yönde, SL1.0/TP1.5-2.5 | 0.216 (484) | 0.239 | %49.7 (167) | 1.29 | %2.88 | %3.46 | 1 |


## 5. 15m (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.4 (eğitim) / %42.2 (test); ort. net R -0.153 / -0.053

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Agresif alım-satım (yön) | 0.016 | 0.015 | +0.031 | +0.032 | ✓ |
| BTC 1s yönü (yön) | 0.182 | 0.21 | -0.028 | +0.079 | ✗ |
| Hacim (yön) | 0.188 | 0.18 | +0.026 | +0.001 | ✗ |
| VWAP bileşeni (yön) | 0.686 | 0.677 | +0.024 | +0.055 | ✓ |
| VWAP'tan uzaklık ATR (yön) | 2.611 | 2.565 | +0.023 | +0.062 | ✓ |
| Saat (UTC) | 11.418 | 11.56 | -0.020 | -0.016 | ✗ |
| Trend (yön) | 0.767 | 0.774 | -0.018 | +0.010 | ✗ |
| Z-Score (yön) | 0.859 | 0.875 | -0.015 | +0.020 | ✗ |
| Üst trend (yön) | 0.658 | 0.664 | -0.013 | +0.010 | ✗ |
| Momentum (yön) | 0.244 | 0.249 | -0.011 | +0.012 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Trend (yön) ≤ 0.17 VE RSI (yön, 50 merkez) ≥ 10.26 VE ATR % ≥ 0.31 | 0.065 (6796) | 0.039 / 0.091 | -0.074 (3077) |

## 5. 15m (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %39.1 (eğitim) / %40.3 (test); ort. net R -0.162 / -0.092

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| BTC 1s yönü (yön) | 0.189 | 0.231 | -0.043 | +0.054 | ✗ |
| Hacim (yön) | 0.192 | 0.185 | +0.025 | -0.002 | ✗ |
| Momentum (yön) | 0.251 | 0.261 | -0.021 | +0.019 | ✗ |
| Saat (UTC) | 11.356 | 11.497 | -0.021 | -0.062 | ✓ |
| Agresif alım-satım (yön) | 0.016 | 0.015 | +0.020 | +0.031 | ✓ |
| Trend (yön) | 0.77 | 0.776 | -0.017 | +0.003 | ✗ |
| RSI (yön, 50 merkez) | 9.194 | 9.33 | -0.017 | +0.045 | ✗ |
| VWAP bileşeni (yön) | 0.684 | 0.678 | +0.016 | +0.056 | ✓ |
| Dip-tepe konumu (yön) | 0.729 | 0.732 | -0.016 | +0.068 | ✗ |
| Z-Score (yön) | 0.892 | 0.907 | -0.015 | +0.014 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Z-Score (yön) ≤ -0.48 VE Saat (UTC) ≤ 7.00 VE Üst trend (yön) ≥ 1.00 | 0.074 (4795) | 0.007 / 0.152 | 0.226 (1835) |

## 5. 1h (piyasa girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %41.5 (eğitim) / %41.0 (test); ort. net R 0.004 / -0.025

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.711 | 0.652 | +0.115 | +0.026 | ✗ |
| Trend (yön) | 0.788 | 0.753 | +0.091 | +0.019 | ✗ |
| RVOL | 1.05 | 1.127 | -0.060 | +0.012 | ✗ |
| Dip-tepe konumu (yön) | 0.727 | 0.718 | +0.055 | +0.123 | ✓ |
| ATR % | 1.424 | 1.465 | -0.053 | -0.009 | ✗ |
| BTC 1s yönü (yön) | 0.243 | 0.275 | -0.033 | -0.029 | ✗ |
| FVG+Likidite (yön) | -0.004 | -0.017 | +0.032 | -0.015 | ✗ |
| Hacim (yön) | 0.193 | 0.186 | +0.031 | +0.091 | ✓ |
| Agresif alım-satım (yön) | 0.013 | 0.012 | +0.031 | +0.072 | ✓ |
| VWAP bileşeni (yön) | 0.397 | 0.386 | +0.028 | +0.109 | ✓ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Üst trend (yön) ≥ 1.00 | 0.077 (34546) | 0.039 / 0.109 | 0.016 (12858) |
| Trend (yön) ≥ 1.00 | 0.079 (32504) | 0.042 / 0.111 | 0.029 (11963) |
| Dip-tepe konumu (yön) ≥ 0.88 VE BTC 1s yönü (yön) ≤ -1.00 VE ATR % ≥ 0.70 | 0.284 (2164) | 0.176 / 0.377 | 0.106 (1449) |
| Dip-tepe konumu (yön) ≥ 0.88 VE BTC 1s yönü (yön) ≤ -1.00 VE ATR % ≤ 1.88 | 0.303 (1689) | 0.208 / 0.374 | 0.099 (1110) |
| Dip-tepe konumu (yön) ≥ 0.88 VE BTC 1s yönü (yön) ≤ -1.00 | 0.238 (2384) | 0.145 / 0.319 | 0.106 (1554) |

## 5. 1h (limit girişli): kazananlar ve kaybedenler

Tüm olaylar: kazanma %40.7 (eğitim) / %39.1 (test); ort. net R -0.029 / -0.072

**Kazanan vs kaybeden girişte o anki durum** (etki = standart fark; ✓ = test döneminde de aynı yönde)

| Özellik | Kazananlarda | Kaybedenlerde | Etki (eğitim) | Etki (test) | |
|---|---|---|---|---|---|
| Üst trend (yön) | 0.697 | 0.646 | +0.096 | +0.027 | ✗ |
| Trend (yön) | 0.78 | 0.751 | +0.076 | -0.000 | ✗ |
| VWAP bileşeni (yön) | 0.387 | 0.406 | -0.050 | +0.071 | ✗ |
| RVOL | 1.109 | 1.18 | -0.050 | +0.008 | ✗ |
| Z-Score (yön) | 0.972 | 1.016 | -0.046 | +0.097 | ✗ |
| RSI (yön, 50 merkez) | 9.678 | 10.03 | -0.045 | +0.056 | ✗ |
| VWAP'tan uzaklık ATR (yön) | 1.022 | 1.068 | -0.041 | +0.068 | ✗ |
| FVG+Likidite (yön) | -0.011 | -0.021 | +0.026 | -0.034 | ✗ |
| ATR % | 1.438 | 1.455 | -0.023 | +0.032 | ✗ |
| Saat (UTC) | 11.654 | 11.515 | +0.020 | -0.096 | ✗ |

| Kural | Eğitim ort R (n) | Eğitim 1./2. yarı | TEST olay ort R (n) |
|---|---|---|---|
| Dip-tepe konumu (yön) ≥ 0.88 VE RSI (yön, 50 merkez) ≤ 13.12 VE Hacim (yön) ≤ 0.38 | 0.334 (1285) | 0.136 / 0.486 | 0.137 (702) |
| Dip-tepe konumu (yön) ≥ 0.88 VE RSI (yön, 50 merkez) ≤ 13.12 VE Agresif alım-satım (yön) ≤ 0.04 | 0.317 (1225) | 0.142 / 0.452 | 0.128 (664) |
| Dip-tepe konumu (yön) ≥ 0.88 VE VWAP bileşeni (yön) ≤ 0.66 VE ATR % ≤ 1.66 | 0.314 (1169) | 0.169 / 0.426 | 0.107 (682) |
| Dip-tepe konumu (yön) ≥ 0.88 VE VWAP'tan uzaklık ATR (yön) ≤ 1.59 VE ATR % ≤ 1.66 | 0.314 (1169) | 0.169 / 0.426 | 0.107 (682) |
| Dip-tepe konumu (yön) ≥ 0.88 VE RSI (yön, 50 merkez) ≤ 13.12 VE Momentum (yön) ≤ 0.86 | 0.312 (1164) | 0.097 / 0.474 | 0.148 (687) |

IC (bilgi katsayısı): gösterge puanı ile sonraki getiri arasındaki sıralama korelasyonu. Piyasada 0.02–0.05 bile anlamlıdır; negatif ise gösterge ters çalışıyor demektir.
Geçmiş performans geleceği garanti etmez.