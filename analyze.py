"""Download, clean, query (SQLite) and build the dashboard. Run: python scripts/analyze.py"""
import json, sqlite3, urllib.request
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
RAW = ROOT / "data/owid.csv"
RAW.parent.mkdir(exist_ok=True)
if not RAW.exists():
    urllib.request.urlretrieve(URL, RAW)

# 1. Clean: real countries only (drops regions and income groups), 1990 onwards
df = pd.read_csv(RAW)
cols = ["country", "iso_code", "year", "population", "co2", "coal_co2", "oil_co2", "gas_co2"]
df = df[df.iso_code.str.len().eq(3) & df.year.ge(1990)][cols].dropna(subset=["co2", "population"])
df["co2_per_capita"] = (df.co2 / df.population * 1e6).round(3)   # tonnes per person
df.to_csv(ROOT / "data/co2_clean.csv", index=False)

# 2. SQL analysis
db = sqlite3.connect(ROOT / "data/co2.db")
df.to_sql("emissions", db, index=False, if_exists="replace")
res = {}
for block in (ROOT / "sql/queries.sql").read_text().split("-- name: ")[1:]:
    name, query = block.split("\n", 1)
    res[name.strip()] = pd.read_sql(query, db)
    res[name.strip()].to_csv(ROOT / f"outputs/{name.strip()}.csv", index=False)
db.close()

# 3. Insights
t, top, g = res["yearly_total"], res["top_emitters"], res["fastest_growth"]
a, b = t.iloc[0], t.iloc[-1]
ind = df[(df.country == "India") & (df.year == b.year)].co2_per_capita.iloc[0]
avg = b.co2 * 1e6 / b.population
insights = [
    f"Total country emissions rose {100*(b.co2/a.co2-1):.0f}% from {int(a.year)} to {int(b.year)}.",
    f"The top 3 emitters ({', '.join(top.country[:3])}) produced {top.share_pct[:3].sum():.0f}% of the {int(b.year)} total.",
    f"India emitted {ind:.1f} t per person, against an average of {avg:.1f} t.",
    f"Among large emitters, {g.country.iloc[0]} grew fastest over ten years ({g.growth_pct.iloc[0]:.0f}%).",
]
(ROOT / "outputs/insights.md").write_text("\n".join(f"- {i}" for i in insights) + "\n")

# 4. Dashboard
payload = {
    "years": sorted(int(y) for y in df.year.unique()),
    "insights": insights,
    "c": {n: {int(r.year): [round(r.co2, 2), r.co2_per_capita,
              *[0 if pd.isna(v) else round(v, 2) for v in (r.coal_co2, r.oil_co2, r.gas_co2)]]
              for r in x.itertuples()} for n, x in df.groupby("country")},
}
html = (ROOT / "scripts/template.html").read_text()
(ROOT / "docs/index.html").write_text(html.replace("__DATA__", json.dumps(payload)))
print("\n".join(insights))
