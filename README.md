# Global CO₂ Emissions: Data Analytics Dashboard

Analysis of real country-level CO₂ data (1990 onwards) using Python, SQL and Power BI.

**Author:** K Purushotham Gowda

## Key findings
- Total country emissions rose 70% from 1990 to 2025.
- The top 3 emitters (China, United States, India) produced 55% of the 2025 total.
- India emitted 2.2 t per person, against an average of 4.6 t.
- Among large emitters, Vietnam grew fastest over ten years (72%).

**Live dashboard:** https://purushothamgowda-16.github.io/carbonlens-co2-analytics/

## Run it
```bash
pip install -r requirements.txt
python analyze.py
```
This downloads the latest data and rebuilds the results and `index.html`. Then open `index.html` (needs internet for Chart.js).

## Files
- `analyze.py`: Python cleaning, analysis and dashboard builder
- `queries.sql`: SQL queries (SQLite)
- `co2_clean.csv`: cleaned data
- `yearly_total.csv`, `top_emitters.csv`, `fastest_growth.csv`, `per_capita_leaders.csv`: query results
- `insights.md`: key findings
- `template.html`, `index.html`: dashboard template and built dashboard
- `measures.dax`, `theme.json`: Power BI measures and theme

## Data and limits
[Our World in Data CO₂ dataset](https://github.com/owid/co2-data), CC BY 4.0. Figures cover fossil fuels and industry, not land-use change. Totals are sums of countries, so they exclude international aviation and shipping. Coal, oil and gas omit cement, flaring and other sources.
