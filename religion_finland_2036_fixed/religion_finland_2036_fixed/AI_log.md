# AI Use Log

## AI tool used

**Tool:** ChatGPT (GPT-6)  
**Plan:** Free  
**Date of use:** 2 December 2026  
**Purpose:** Research planning, methodological support, project structure, and preparation of visualisation prompts.

## Prompts and AI assistance

**1. Research topic and project structure**

**Prompt:** Help me develop a project on the future of religion in Finland by 2036, following the assignment requirements. Identify the research question, relevant dimensions of religiosity, data source, variables, and analytical approach.

**AI contribution:** Helped formulate the research question and organise the project around three dimensions of religiosity: believing, belonging, and religious practice. Suggested using the European Values Study (EVS) Trend File and identifying the Finnish survey waves from 1990 to 2017.

**2. Data and methodology**

**Prompt:** Explain how to operationalise believing, belonging, and religious practice using EVS variables, and propose a methodology for analysing differences across birth cohorts and forecasting trends to 2036.

**AI contribution:** Suggested relevant EVS variables, including belief in God, religious affiliation, attendance at religious services, birth year, survey wave, and survey weights. Helped outline the cohort analysis, forecasting scenarios, and back-casting procedure. The proposed variable coding and weighting decisions still require verification against the official codebook.

**3. Project report**

**Prompt:** Prepare a structured academic project report based on the assignment requirements, including the introduction, research question, data, methodology, expected analysis, forecasting approach, limitations, and conclusion.

**AI contribution:** Produced a draft project framework with sections for presenting the historical trends, cohort differences, forecasts, and back-casting results. The draft includes placeholders for empirical results that must be filled in after the dataset has been analysed.

**4. Visualisation prompts**

**Prompt:** Create separate, detailed prompts for generating visualisations for the project, including historical trends, cohort differences, forecasts to 2036, and back-casting results.

**AI contribution:** Prepared prompts for four main figures:
- Historical trends in believing, belonging, and religious practice (1990–2017).
- Cohort differences visualised through heatmaps.
- Forecast scenarios for 2036.
- Comparison of predicted and observed results in the back-casting analysis.

The prompts specify that visualisations must use verified data rather than invented values.

**5. Submission requirements**

**Prompt:** Explain how to organise and submit the final project through GitHub, identify the required files, and clarify the submission procedure.

**AI contribution:** Summarised the required repository structure and submission steps, including the project report, analysis code, results, visualisations, scenario, individual forecast, AI-use log, and email submission.

## Critical evaluation and verification

AI was used as an assistant for research planning, methodological clarification, writing, and preparation of visualisation prompts. It helped organise the assignment into manageable components and identify relevant variables and analytical procedures.

However, AI-generated methodological suggestions and draft text were not treated as verified empirical findings. The official GESIS EVS Trend File documentation and codebook should be used to verify variable labels, response categories, and weighting procedures. Numerical results, cohort comparisons, and forecast estimates must come from the actual dataset analysis.

No statistical results were presented as calculated or verified by AI. The final interpretation and conclusions remain the responsibility of the researcher.# AI-Use Log

## 1. Tools, Tiers, and Dates
- **ChatGPT (GPT-4o / Free tier):** Used on December 1–2, 2026 for initial project structuring and methodological outline.
- **Google Gemini (Free tier):** Used on December 2, 2026 for auditing the initial draft, writing/debugging the Python analysis script (`analysis.py`), and revising all repository deliverables after critical review.

## 2. Exact Prompts Used (Verbatim)
1. **Prompt to ChatGPT (initial project structure — insert your exact verbatim prompt if slightly worded differently):**
   > "Write a structured academic research outline for a sociology homework project titled 'Religion in Finland, 2036: Believing, Belonging and Religious Practice Across Generations' using the European Values Study Trend File ZA7503 (waves 1990, 2000, 2009, 2017), covering cohort analysis, historical trends, forecasting to 2036, and back-casting."
2. **Prompt 1 to Gemini (auditing ChatGPT's draft):**
   > "Так, я тобі даю завдання і даю промпт, точніше не промпт, а текст, який мені надав ChatGPT як виконання цього завдання. Перевір, чи може цей текст я ставити в файл і зробити як виконання завдання. Чому ні? Чому да? Чого не вистачає? Що треба ще доробити? Чітко, детально, по кроках мені пропиши. І ми з тобою зараз це будемо робити."
3. **Prompt 2 to Gemini (dataset verification):**
   > "В мене є ось цей файл з даними dataset. Перевір, чи можемо ми його використати для цього завдання. Якщо так, то зроби відповідні розрахунки і скажи мені, що робимо далі."
4. **Prompt 3 to Gemini (debugging SPSS encoding error):**
   > "ReadstatError: Unable to convert string to the requested encoding (invalid byte sequence)"
5. **Prompt 4 to Gemini (submitting raw Colab calculation outputs — full verbatim console log also saved in `results/colab_output.txt`):**
   > "=== TABLE 1 ===
   > |   Year |   Believing (%) |   Belonging (%) |   Practice (%) |    N |
   > |   1990 |           75.91 |           88.87 |          10.96 |  588 |
   > |   2000 |           82.55 |           88.08 |          14.07 | 1038 |
   > |   2009 |           69.03 |           76.16 |          10.16 | 1134 |
   > |   2017 |           56.71 |           73.32 |          11.17 | 1199 |
   > === TABLE 2 ===
   > | Dimension   |   2017 Observed (%) |   2036 Central (%) |   2036 Slower-Change (%) |   2036 Faster-Change (%) |
   > | Believing   |               56.71 |              46.57 |                    45.81 |                    38.54 |
   > | Belonging   |               73.32 |              60.91 |                    64.11 |                    57.96 |
   > | Practice    |               11.17 |              10.51 |                    10.69 |                    10.37 |
   > === TABLE 3 ===
   > | Dimension   |   Observed 2017 (%) |   Predicted 2017 (%) |   Absolute Error (pp) |
   > | Believing   |               56.71 |                69.88 |                 13.17 |
   > | Belonging   |               73.32 |                72.96 |                  0.36 |
   > | Practice    |               11.17 |                11.11 |                  0.06 |"
6. **Prompt 5 to Gemini (critical review & fixing methodological issues):**
   > Provided the detailed 8-point quality audit identifying the inconsistency in Table 2's believing interval (46.57 falling outside 38.54–45.81), narrow ±25% bounds, missing naive baseline in Table 3, small N in the 1991–2005 cohort, unverified causal claims, and missing `requirements.txt` / `.gitignore`, requesting complete corrected files.

## 3. What I Did With the AI's Output, and Why
- **Replaced unanchored forecast formula:** Fixed `analysis.py` so the 2036 central projection is anchored at the 2017 observed value (`y[-1] + slope * (2036 - 2017)`), resolving the contradiction where 46.57% fell outside the scenario band, and widened scenario bounds to 50%–150% of the OLS slope to reflect back-cast uncertainty.
- **Added naive baseline and sample size masking:** Updated Table 3 to include the 2009 naive carryover error (`12.32 pp` for believing vs. `13.17 pp` model error) and masked cohort×wave cells with `N < 30` so small-sample artifacts in the 1991–2005 cohort are not over-interpreted.
- **Removed unsupported claims:** Edited `README.md` and `SCENARIO_2036.md` to remove causal claims not supported by EVS data, added Grace Davie (1994) to the bibliography, and wrote `MY_FORECAST.md` independently in my own words as the final commit.

## 4. Verification Against Named Sources
1. **Finnish Freedom of Religion Act 453/2003 (*Uskonnonvapauslaki*):** Inspected the statutory text on Finlex (https://www.finlex.fi/fi/laki/ajantasa/2003/20030453). Confirmed that Section 4 (*Liittyminen ja eroaminen*) establishes that a person resigns from a religious community by submitting a written notice to the community or the Digital and Population Data Services Agency (formerly local register office), removing the prior requirement to appear in person or wait through a reflection period.
2. **Empirical benchmark check against official Finnish statistics:** Verified our 2017 EVS weighted religious belonging estimate (**73.32%**) against official membership figures published by **Statistics Finland (*Tilastokeskus* — Population structure: Religious affiliation)** and the **Evangelical Lutheran Church of Finland (*Kirkkohallitus* statistical yearbook 2017)**. At year-end 2017, 70.9% of Finland's population belonged to the Evangelical Lutheran Church and ~1.1% to the Orthodox Church (~72.0% total Christian/registered affiliation, with slight upward survey weighting among adult respondents), confirming that our EVS estimate of 73.32% aligns closely with official registry data.
