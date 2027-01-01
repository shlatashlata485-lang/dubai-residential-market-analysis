"""Dubai residential sales analysis, 2018-2025. Run from the repo root: python src/analysis.py"""
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT, CH = ROOT / "outputs", ROOT / "charts"
OUT.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)

df = pd.read_csv(ROOT / "data" / "dubai_residential_sales_monthly.csv")

# --- Validation ---
key = ["month", "master_project", "dld_area", "sale_type", "property_type"]
num = ["sales", "total_aed", "median_price_aed", "median_aed_per_sqft"]
assert not df.duplicated(key).any(), "duplicate grain"
assert df[num].notna().all().all(), "missing values"
assert (df[num] > 0).all().all(), "non-positive values"
assert (df.sales >= 3).all(), "publisher suppression rule broken"
assert set(df.sale_type) == {"Off-plan", "Ready"}
assert set(df.property_type) == {"apartment", "villa"}

df["year"] = df.month.str[:4].astype(int)
full = df[df.year <= 2025].copy()          # 2026 holds January only
assert full.groupby("year").month.nunique().eq(12).all()

# --- Yearly KPIs (SQL) ---
con = sqlite3.connect(":memory:")
full.to_sql("sales", con, index=False)
yearly = pd.read_sql((ROOT / "sql" / "yearly_kpis.sql").read_text(), con)
assert yearly.sales.sum() == full.sales.sum()
yearly.to_csv(OUT / "yearly_kpis.csv", index=False)

# --- Like-for-like price change, 2021 vs 2025 ---
def wavg(g):
    return (g.median_aed_per_sqft * g.sales).sum() / g.sales.sum()

seg = ["master_project", "property_type", "sale_type"]
rows = []
for k, g in full[full.year.isin([2021, 2025])].groupby(seg):
    a, b = g[g.year == 2021], g[g.year == 2025]
    if a.sales.sum() >= 100 and b.sales.sum() >= 100:
        p0, p1 = wavg(a), wavg(b)
        rows.append((*k, a.sales.sum(), b.sales.sum(), p0, p1, (p1 / p0 - 1) * 100))
lfl = pd.DataFrame(rows, columns=seg + ["sales_2021", "sales_2025", "psf_2021", "psf_2025", "change_pct"])
lfl = lfl.sort_values("change_pct", ascending=False)
lfl.round(1).to_csv(OUT / "like_for_like_2021_2025.csv", index=False)

# --- Where 2025 demand sits ---
top = (full[full.year == 2025].groupby("master_project")[["sales", "total_aed"]].sum()
       .sort_values("sales", ascending=False))
top["share_pct"] = top.sales / top.sales.sum() * 100
top.head(10).round(1).to_csv(OUT / "top_projects_2025.csv")

# --- Charts ---
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 11})
def save(name):
    plt.tight_layout(); plt.savefig(CH / name, dpi=160); plt.close()

mix = full.pivot_table(index="year", columns="sale_type", values="sales", aggfunc="sum")
mix.plot.bar(stacked=True, figsize=(9, 5), color=["#1f4e79", "#c9a227"], rot=0)
plt.title("Dubai residential sales by year"); plt.ylabel("Registered sales"); plt.xlabel("")
save("01_sales_volume.png")

plt.figure(figsize=(9, 5))
for t, c in [("apartment", "#1f4e79"), ("villa", "#c9a227")]:
    s = full[full.property_type == t].groupby("year").apply(wavg, include_groups=False)
    plt.plot(s.index, s.values, marker="o", label=t, color=c)
plt.title("AED per sq ft (sales-weighted average of monthly medians)"); plt.legend()
save("02_price_per_sqft.png")

t = top.head(10).iloc[::-1]
plt.figure(figsize=(9, 5)); plt.barh(t.index.str.title(), t.sales, color="#1f4e79")
plt.title("Top 10 master projects by 2025 sales"); save("03_top_projects_2025.png")

print(yearly.to_string(index=False))
print("LFL segments", len(lfl), "median change", round(lfl.change_pct.median(), 1), "share up", round((lfl.change_pct > 0).mean() * 100, 1))
print(lfl.groupby(["property_type", "sale_type"]).change_pct.agg(["count", "median"]).round(1))
print(lfl.head(5).round(1).to_string(index=False)); print(lfl.tail(5).round(1).to_string(index=False))
print(top.head(10).round(1).to_string()); print("top10 share", round(top.head(10).share_pct.sum(), 1))

# --- Cross-check January 2026 against an independent aggregation ---
print("this dataset Jan 2026:", int(df[df.month == "2026-01"].sales.sum()), "rows", len(df), "sales", int(df.sales.sum()), "projects", df.master_project.nunique())
