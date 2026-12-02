# Religion in Finland, 2036: Believing, Belonging and Religious Practice Across Generations

## 1. Introduction
Religion in Europe has changed substantially over recent decades, but this change cannot be described through a single indicator. A person may believe in God without belonging to a religious institution, belong without attending services, or take part in religious activities for cultural rather than strictly religious reasons.

This project examines religious change in Finland through three dimensions: believing, belonging, and religious practice. It compares birth cohorts across survey waves and uses historical linear trends to construct exploratory scenarios for 2036.

**Research question:** How have believing, belonging, and religious practice changed across generations in Finland, and what range of values is plausible by 2036?

## 2. Data and sources
The analysis uses the **European Values Study (EVS) Trend File 1981–2017, ZA7503 (version 3.0.0)**. While the assignment prompt mentions the joint EVS/WVS file, that cross-sectional file contains only one recent wave per country; ZA7503 is used here because the project requires at least three historical survey waves. Finland (`S003 = 246`) has four waves:
- **1990:** N = 588
- **2000:** N = 1,038
- **2009:** N = 1,134
- **2017:** N = 1,199

Source: GESIS Data Archive, https://search.gesis.org/research_data/ZA7503

Variables used:
- `S003`: country identifier (`246` = Finland)
- `S020`: survey year
- `X002`: respondent's year of birth
- `F050`: belief in God
- `F024`: belonging to a religious denomination
- `F028`: frequency of attending religious services
- `S017`: survey weight

## 3. Operationalisation and how to run
- **Believing (`F050`):** Percentage of valid respondents who report believing in God (`1 = Yes`, `0 = No`).
- **Belonging (`F024`):** Percentage of valid respondents reporting affiliation with a religious denomination (`1 = Yes`, `0 = No`).
- **Practice (`F028`):** Percentage of valid respondents attending religious services at least once a month (codes `1–3`).

Negative codes (missing, refused, don't know) are excluded from denominators. Survey weights (`S017`) are applied; missing weights are set to `1.0`, and rows with zero or negative weights are excluded.

### How to run
1. Install dependencies: `pip install -r requirements.txt`
2. Place `ZA7503_v3-0-0.sav` (or `.zip`) in the root directory or inside `data/` (see `data/README.txt`).
3. Run `python analysis.py` (the script reads the `.sav` file using `encoding="latin1"` to handle legacy SPSS character encoding and outputs all CSV tables to `results/` and PNG charts to `figures/`).

## 4. Cohort analysis
Respondents are grouped into five birth cohorts: `1900–1945`, `1946–1960`, `1961–1975`, `1976–1990`, and `1991–2005`. Across the main adult cohorts (`1900–1945` through `1976–1990`), younger generations generally report lower levels of belief in God and religious belonging than older generations. For example, in 2017, 78.0% of the `1900–1945` cohort believed in God compared with 36.4% of the `1976–1990` cohort.

However, this pattern is not uniform once sample sizes are examined:
- **Small cell sizes in the youngest cohort (`1991–2005`):** Because EVS surveys respondents aged 18 and older, the `1991–2005` cohort in 2009 consists essentially of respondents born in 1991, and in 2017 only of those born between 1991 and 1999. Its apparent spikes (such as 94.2% belonging and 20.8% monthly practice in 2009, or 79.0% belonging in 2017) reflect small cell counts (`N < 30` in 2009) rather than a genuine religious revival. In `analysis.py` and `Figure_1_cohorts.png`, cells with `N < 30` are masked (`NaN`); exact cell counts are saved in `results/cohort_N.csv`.
- **Sampling noise in closed cohorts:** Older cohorts also show fluctuations between waves that a closed cohort should not exhibit (for instance, belonging in the `1900–1945` cohort rises from 79.1% in 2009 to 88.1% in 2017), reflecting sampling variation and differential mortality.

*(Note: After running `analysis.py` in Colab, replace any cell below where `results/cohort_N.csv` shows `N < 30` with `—`.)*

**Believing in God by birth cohort and wave (%):**

| Birth cohort | 1990 | 2000 | 2009 | 2017 |
|:-------------|-----:|-----:|-----:|-----:|
| 1900–1945    | 86.6 | 93.3 | 73.3 | 78.0 |
| 1946–1960    | 76.2 | 79.2 | 76.2 | 68.3 |
| 1961–1975    | 56.5 | 78.5 | 74.2 | 60.3 |
| 1976–1990    | —    | 68.4 | 49.1 | 36.4 |
| 1991–2005    | —    | —    | 61.5* | 39.6 |

**Religious belonging by birth cohort and wave (%):**

| Birth cohort | 1990 | 2000 | 2009 | 2017 |
|:-------------|-----:|-----:|-----:|-----:|
| 1900–1945    | 88.1 | 88.5 | 79.1 | 88.1 |
| 1946–1960    | 90.1 | 85.8 | 76.5 | 80.0 |
| 1961–1975    | 86.8 | 89.7 | 78.0 | 66.8 |
| 1976–1990    | —    | 88.8 | 69.2 | 58.6 |
| 1991–2005    | —    | —    | 94.2* | 79.0 |

**Monthly religious practice by birth cohort and wave (%):**

| Birth cohort | 1990 | 2000 | 2009 | 2017 |
|:-------------|-----:|-----:|-----:|-----:|
| 1900–1945    | 18.1 | 23.3 | 14.1 | 23.3 |
| 1946–1960    |  6.5 | 12.9 | 11.6 |  9.6 |
| 1961–1975    | 11.4 |  6.6 |  7.3 | 10.9 |
| 1976–1990    | —    |  7.5 |  6.5 |  6.9 |
| 1991–2005    | —    | —    | 20.8* |  5.0 |

*\*Small cell size (`N < 30`); masked in `results/cohort_*.csv` and `Figure_1_cohorts.png`.*

![Figure 1: Believing, belonging and practice by birth cohort and survey wave](figures/Figure_1_cohorts.png)

## 5. Historical trends
Between 1990 and 2017, the three dimensions followed distinct trajectories. Belief in God rose temporarily from 75.91% in 1990 to 82.55% in 2000 before falling sharply to 56.71% in 2017 (-19.20 percentage points overall). Religious belonging declined steadily from 88.87% in 1990 to 73.32% in 2017 (-15.55 percentage points), a shift possibly related to the 2003 Finnish Freedom of Religion Act (453/2003), which simplified procedures for resigning from religious communities. Monthly service attendance remained flat within a narrow band of 10–14%.

**Table 1: Weighted percentages for believing, belonging and practice (1990–2017)**

| Year | Believing (%) | Belonging (%) | Practice (%) | N |
|-----:|--------------:|--------------:|-------------:|-----:|
| 1990 | 75.91 | 88.87 | 10.96 | 588 |
| 2000 | 82.55 | 88.08 | 14.07 | 1038 |
| 2009 | 69.03 | 76.16 | 10.16 | 1134 |
| 2017 | 56.71 | 73.32 | 11.17 | 1199 |

![Figure 2: Historical trends in the three dimensions of religiosity, 1990–2017](figures/Figure_2_historical.png)

## 6. Forecasting to 2036
To ensure internal consistency between point projections and scenario bounds, all 2036 projections are anchored at the last observed survey wave (2017):
- **Central projection:** `2017 value + OLS_slope × (2036 − 2017)`
- **Slower-change scenario:** `50%` of the historical OLS rate of change applied from 2017 to 2036
- **Faster-change scenario:** `150%` of the historical OLS rate of change applied from 2017 to 2036

The wide 50%–150% range reflects the substantial post-2000 volatility observed in the back-cast. These bounds represent exploratory scenario assumptions rather than formal statistical confidence intervals.

**Table 2: Central 2036 projections and scenario bounds anchored at 2017**

| Dimension | 2017 Observed (%) | OLS slope (pp/yr) | 2036 Slower-Change (%) | 2036 Central (%) | 2036 Faster-Change (%) |
|:----------|------------------:|------------------:|-----------------------:|-----------------:|-----------------------:|
| Believing | 56.71 | -0.761 | 49.48 | 42.25 | 35.02 |
| Belonging | 73.32 | -0.648 | 67.16 | 61.01 | 54.85 |
| Practice  | 11.17 | -0.035 | 10.84 | 10.51 | 10.17 |

![Figure 3: Forecast scenarios for religiosity in Finland, 1990–2036](figures/Figure_3_forecast.png)

## 7. Back-casting and model evaluation
To test the linear trend approach, the 2017 wave was excluded, an OLS line was fitted on 1990–2009, and 2017 values were predicted. Model accuracy is compared against a **naive baseline** that simply carries the 2009 value forward to 2017.

**Table 3: Back-casting validation against 2017 observations and naive baseline**

| Dimension | Observed 2017 (%) | Model predicted 2017 (%) | Model abs. error (pp) | Naive (2009 value) (%) | Naive abs. error (pp) |
|:----------|------------------:|-------------------------:|----------------------:|-----------------------:|----------------------:|
| Believing | 56.71 | 69.88 | 13.17 | 69.03 | 12.32 |
| Belonging | 73.32 | 72.96 | 0.36  | 76.16 | 2.84  |
| Practice  | 11.17 | 11.11 | 0.06  | 10.16 | 1.01  |

![Figure 4: Back-casting validation, comparing predicted and observed values in 2017](figures/Figure_4_backcasting.png)

The model outperforms the naive baseline for institutional belonging (0.36 pp vs. 2.84 pp error) and monthly practice (0.06 pp vs. 1.01 pp error—though the practice series is nearly flat, so low error largely reflects stability rather than predictive power). For belief in God, however, the linear model performs slightly worse than the naive carryover (13.17 pp vs. 12.32 pp error) because the 2000 peak masks the steep post-2000 decline.

## 8. Discussion and limitations
The findings invert Grace Davie's (1994) classic "believing without belonging" thesis: Finland displays **"belonging without believing."** In 2017, 73.32% of respondents belonged to a religious denomination while 56.71% believed in God and 11.17% attended services monthly. Under the 2036 scenarios, formal affiliation (54.9%–67.2%) remains roughly 18–19 percentage points above personal belief in God (35.0%–49.5%). While cohort differences suggest generational replacement is a plausible mechanism behind this shift, the aggregate forecast extrapolates total population trends rather than modeling cohort turnover directly.

Key limitations:
1. **Small number of waves:** Only four survey waves (1990–2017) limit the ability to model non-linear structural breaks.
2. **Back-cast underperformance for belief:** Linear extrapolation overestimated 2017 belief by 13.17 pp and did not beat a naive carryover, motivating our wide 50%–150% scenario bounds.
3. **Small cohort cells and sampling noise:** The `1991–2005` cohort has very few observations in 2009 and 2017, and older cohorts show wave-to-wave sampling fluctuations.
4. **Age-Period-Cohort (APC) identification:** Descriptive cohort tables cannot formally separate age, period, and cohort effects.

## 9. Conclusion
Separating believing, belonging, and practice reveals that religious change in Finland is uneven across dimensions. Regular attendance has plateaued around 10–11%, while institutional belonging declines more slowly than personal belief in God. By 2036, roughly three in five Finns are projected to retain religious affiliation even as belief in God falls below 50%.

## References
- Davie, G. (1994). *Religion in Britain since 1945: Believing without Belonging*. Blackwell.
- European Values Study. *EVS Trend File 1981–2017 (ZA7503), Version 3.0.0.* GESIS Data Archive. https://search.gesis.org/research_data/ZA7503
- Finnish Freedom of Religion Act 453/2003 (*Uskonnonvapauslaki*). Finlex. https://www.finlex.fi/fi/laki/ajantasa/2003/20030453
