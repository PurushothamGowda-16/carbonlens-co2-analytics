# Global CO₂ Emissions: Data Analytics Dashboard

Analysis of real country-level CO₂ data (1990 onwards) using Python, SQL and Power BI.

**Author:** K Purushotham Gowda

## Key findings
- Total country emissions rose 70% from 1990 to 2025.
- The top 3 emitters (China, United States, India) produced 55% of the 2025 total.
- India emitted 2.2 t per person, against an average of 4.6 t.
- Among large emitters, Vietnam grew fastest over ten years (72%).

## Run it
```bash
pip install -r requirements.txt
python scripts/analyze.py
```
Then open `docs/index.html` (needs internet for Chart.js).

To host it free: repository Settings → Pages → Deploy from a branch → `main`, folder `/docs`.

## Structure
- `scripts/`: Python cleaning, analysis and dashboard builder
- `sql/`: queries (SQLite)
- `outputs/`: query results and findings
- `docs/`: interactive web dashboard
- `powerbi/`: build guide, DAX measures and theme

## Data and limits
[Our World in Data CO₂ dataset](https://github.com/owid/co2-data), CC BY 4.0. Figures cover fossil fuels and industry, not land-use change. Totals are sums of countries, so they exclude international aviation and shipping. Coal, oil and gas omit cement, flaring and other sources.
