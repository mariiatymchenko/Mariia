import glob
import os
import zipfile
import numpy as np
import pandas as pd
import pyreadstat
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)
os.makedirs("figures", exist_ok=True)

MIN_N = 30  # cohort x wave cells smaller than this are masked as unreliable

# 1. Find the dataset (.sav or .zip) in the working directory or in data/
sav_files = glob.glob("*.sav") + glob.glob("data/*.sav")
zip_files = glob.glob("*.zip") + glob.glob("data/*.zip")
if not sav_files and zip_files:
    with zipfile.ZipFile(zip_files[0], "r") as z:
        z.extractall("data")
    sav_files = glob.glob("data/*.sav")

if not sav_files:
    raise FileNotFoundError("ZA7503 .sav/.zip not found (put it next to this script or in data/).")

sav_path = sav_files[0]

# 2. Read metadata and required variables (latin1 handles legacy SPSS encoding)
_, meta = pyreadstat.read_sav(sav_path, metadataonly=True, encoding="latin1")
col_map = {c.upper(): c for c in meta.column_names}
needed = ["S003", "S020", "X002", "F050", "F024", "F028", "S017"]
actual_cols = [col_map[c] for c in needed if c in col_map]

df, meta = pyreadstat.read_sav(sav_path, usecols=actual_cols, encoding="latin1")
df.columns = [c.upper() for c in df.columns]

# 3. Filter for Finland (ISO 3166-1 numeric code 246)
fin = df[df["S003"] == 246].copy()

# 4. Operationalisation (negative codes = missing/refused/don't know -> NaN)
fin["believing"] = np.where(fin["F050"] == 1, 100.0, np.where(fin["F050"] == 0, 0.0, np.nan))
fin["belonging"] = np.where(fin["F024"] == 1, 100.0, np.where(fin["F024"] == 0, 0.0, np.nan))
fin["practice"] = np.where(fin["F028"].isin([1, 2, 3]), 100.0,
                           np.where(fin["F028"] > 3, 0.0, np.nan))

# 5. Weights: missing -> 1.0; zero or negative weights are excluded
fin["weight"] = fin["S017"].fillna(1.0)
fin = fin[fin["weight"] > 0].copy()

DIMS = {"believing": "Believing", "belonging": "Belonging", "practice": "Practice"}

def w_mean(g, col):
    v = g[[col, "weight"]].dropna()
    return np.average(v[col], weights=v["weight"]) if len(v) > 0 else np.nan

# 6. Table 1: Historical trends by survey wave
t1_rows = []
for w in sorted(fin["S020"].dropna().unique()):
    sub = fin[fin["S020"] == w]
    row = {"Year": int(w)}
    for m, lab in DIMS.items():
        row[f"{lab} (%)"] = round(w_mean(sub, m), 2)
    row["N"] = len(sub)
    t1_rows.append(row)
df_t1 = pd.DataFrame(t1_rows)
years = df_t1["Year"].values

# 7. Cohort analysis (right-inclusive bins; mask cells with N < MIN_N)
bins = [1899, 1945, 1960, 1975, 1990, 2005]
labels = ["1900-1945", "1946-1960", "1961-1975", "1976-1990", "1991-2005"]
fin["cohort"] = pd.cut(fin["X002"], bins=bins, labels=labels)
fc = fin.dropna(subset=["cohort"])

cell_rows = []
for (c, w), g in fc.groupby(["cohort", "S020"], observed=True):
    row = {"cohort": str(c), "year": int(w), "N": len(g)}
    for m in DIMS:
        row[m] = w_mean(g, m)
    cell_rows.append(row)
cells = pd.DataFrame(cell_rows)

cohort_N = cells.pivot(index="cohort", columns="year", values="N").reindex(labels)
cohort_tabs = {}
for m in DIMS:
    t = cells.pivot(index="cohort", columns="year", values=m).reindex(labels).round(1)
    cohort_tabs[m] = t.where(cohort_N >= MIN_N)

# 8. Forecast to 2036 anchored at the last observed wave (2017)
#    Central = 100% of OLS slope delta; Slower = 50%; Faster = 150%.
#    These represent scenario bounds, not statistical confidence intervals.
t2_rows = []
for m, lab in DIMS.items():
    y = df_t1[f"{lab} (%)"].values
    slope, _ = np.polyfit(years, y, 1)
    delta = slope * (2036 - years[-1])
    t2_rows.append({
        "Dimension": lab,
        "2017 Observed (%)": y[-1],
        "OLS slope (pp/year)": round(slope, 3),
        "2036 Slower-Change (%)": round(float(np.clip(y[-1] + 0.5 * delta, 0, 100)), 2),
        "2036 Central (%)": round(float(np.clip(y[-1] + 1.0 * delta, 0, 100)), 2),
        "2036 Faster-Change (%)": round(float(np.clip(y[-1] + 1.5 * delta, 0, 100)), 2),
    })
df_t2 = pd.DataFrame(t2_rows)

# 9. Back-cast: fit on 1990-2009 -> predict 2017; compare with Naive (2009 carried forward)
t3_rows = []
for m, lab in DIMS.items():
    y = df_t1[f"{lab} (%)"].values
    s_b, i_b = np.polyfit(years[:-1], y[:-1], 1)
    pred = float(np.clip(i_b + s_b * years[-1], 0, 100))
    naive = y[-2]
    t3_rows.append({
        "Dimension": lab,
        "Observed 2017 (%)": y[-1],
        "Model predicted 2017 (%)": round(pred, 2),
        "Model abs. error (pp)": round(abs(pred - y[-1]), 2),
        "Naive (2009 value) (%)": naive,
        "Naive abs. error (pp)": round(abs(naive - y[-1]), 2),
    })
df_t3 = pd.DataFrame(t3_rows)

# 10. Save all tables to results/
df_t1.to_csv("results/table1_trends.csv", index=False)
df_t2.to_csv("results/table2_forecast.csv", index=False)
df_t3.to_csv("results/table3_backcast.csv", index=False)
cohort_N.to_csv("results/cohort_N.csv")
for m in DIMS:
    cohort_tabs[m].to_csv(f"results/cohort_{m}.csv")

print("TABLE 1\n", df_t1.to_string(index=False))
print("\nTABLE 2\n", df_t2.to_string(index=False))
print("\nTABLE 3\n", df_t3.to_string(index=False))
print("\nCOHORT N (respondents per cell)\n", cohort_N.to_string())
for m in DIMS:
    print(f"\nCOHORT {m.upper()} (cells with N<{MIN_N} masked)\n", cohort_tabs[m].to_string())

# 11. Generate and save 4 figures into figures/
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)
titles = {"believing": "Believing in God", "belonging": "Religious Belonging", "practice": "Monthly Practice"}
for ax, m in zip(axes, DIMS):
    cohort_tabs[m].T.plot(ax=ax, marker="o")
    ax.set_title(titles[m])
    ax.set_xlabel("Survey Year")
    ax.set_xticks(list(years))
    ax.grid(True, alpha=0.3)
axes[0].set_ylabel(f"Percentage (%)  (cells with N<{MIN_N} omitted)")
plt.tight_layout()
plt.savefig("figures/Figure_1_cohorts.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
for lab in DIMS.values():
    plt.plot(df_t1["Year"], df_t1[f"{lab} (%)"], marker="o", linewidth=2, label=lab)
plt.title("Historical Trends in Religiosity in Finland (1990–2017)")
plt.xlabel("Survey Year")
plt.ylabel("Weighted Percentage (%)")
plt.ylim(0, 100)
plt.xticks(list(years))
plt.grid(True, alpha=0.3)
plt.legend()
plt.savefig("figures/Figure_2_historical.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 5.5))
colors = {"Believing": "#1f77b4", "Belonging": "#ff7f0e", "Practice": "#2ca02c"}
for lab in DIMS.values():
    c = colors[lab]
    y = df_t1[f"{lab} (%)"].values
    r = df_t2[df_t2["Dimension"] == lab].iloc[0]
    plt.plot(years, y, marker="o", color=c, linewidth=2, label=f"{lab} (Observed)")
    plt.plot([2017, 2036], [y[-1], r["2036 Central (%)"]], "--", color=c, label=f"{lab} (2036 Central)")
    plt.fill_between([2017, 2036], [y[-1], r["2036 Slower-Change (%)"]],
                     [y[-1], r["2036 Faster-Change (%)"]], color=c, alpha=0.15)
plt.title("Forecast Scenarios for Religiosity in Finland (1990–2036)")
plt.xlabel("Year")
plt.ylabel("Percentage (%)")
plt.ylim(0, 100)
plt.grid(True, alpha=0.3)
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig("figures/Figure_3_forecast.png", dpi=300)
plt.close()

x = np.arange(len(df_t3))
width = 0.27
fig, ax = plt.subplots(figsize=(9, 5))
b1 = ax.bar(x - width, df_t3["Observed 2017 (%)"], width, label="Observed 2017")
b2 = ax.bar(x, df_t3["Model predicted 2017 (%)"], width, label="Model prediction (trend 1990–2009)")
b3 = ax.bar(x + width, df_t3["Naive (2009 value) (%)"], width, label="Naive (2009 value carried forward)")
for b in (b1, b2, b3):
    ax.bar_label(b, fmt="%.1f", fontsize=8)
ax.set_xticks(x)
ax.set_xticklabels(df_t3["Dimension"])
ax.set_ylabel("Percentage (%)")
ax.set_title("Back-casting Validation: Observed vs. Predicted 2017")
ax.set_ylim(0, 100)
ax.legend()
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("figures/Figure_4_backcasting.png", dpi=300)
plt.close()

print("\nAnalysis complete. Tables saved in results/, figures saved in figures/.")
