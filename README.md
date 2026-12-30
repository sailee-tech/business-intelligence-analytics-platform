# Business Intelligence & Data Analytics Platform
**SQL · Python · Pandas · Power BI**

An end-to-end sales and business performance analytics solution. It transforms synthetic transaction data into validated datasets, SQL analysis, business KPIs and executive dashboard views.

> The sample data is synthetic. Dashboard images and GIF are static previews generated from this dataset. Follow the Power BI build guide to recreate the report with functional slicers and cross-filtering in Power BI Desktop.

## 1. Business problem
A retail business needs to understand sales performance across time, products and regions. Transaction files alone do not easily answer how much revenue and gross profit were generated, whether sales are improving, which categories and regions contribute most, and how performance compares with targets.

## 2. Solution overview
- Extract sales, product and monthly target CSV files.
- Validate and clean records using Python and Pandas.
- Calculate revenue, total cost and gross profit.
- Produce fact and dimension tables for analytics.
- Load curated data into SQLite.
- Use SQL to answer business questions.
- Design two dashboard pages for executive and product/region analysis.

## 3. Architecture
```text
CSV source data
    ↓
Python + Pandas ETL (validate / clean / transform)
    ├── Curated CSV fact and dimension tables
    └── SQLite analytics database
             ↓
       SQL analysis
             ↓
 Power BI data model + DAX measures
             ↓
 Executive Overview + Product & Region Analysis
```

## 4. Dashboard demo

### Page 1 — Executive Overview
![Executive Overview](docs/dashboard/executive_overview.png)

### Page 2 — Product & Region Analysis
![Product and Region Analysis](docs/dashboard/product_region_analysis.png)

### Short walkthrough
![Dashboard demo](docs/demo.gif)

The PNG/GIF previews show the intended design and data-driven charts. The filter controls are visual placeholders, not functioning slicers. Build the interactive report using `powerbi/POWER_BI_BUILD_GUIDE.md`.

## 5. What each dashboard shows
**Executive Overview:** Total Revenue, Gross Profit, Profit Margin, Total Orders, monthly revenue trend, revenue by region and category contribution.

**Product & Region Analysis:** top five products by revenue, gross profit by region, and revenue-versus-profit comparison by category. Use this page to investigate product mix and regional performance.

## 6. KPI definitions
| KPI | Calculation | Business meaning |
|---|---|---|
| Total Revenue | Sum of quantity × selling price | Sales generated |
| Total Cost | Sum of quantity × unit cost | Direct product cost |
| Gross Profit | Revenue − Total Cost | Profit before operating expenses |
| Profit Margin % | Gross Profit ÷ Revenue × 100 | Profitability efficiency |
| Total Orders | Distinct order count | Transaction volume |
| Units Sold | Sum of quantity | Product volume |
| Average Order Value | Revenue ÷ Orders | Average sales value per order |
| Target Achievement % | Actual revenue ÷ target × 100 | Progress against plan |

## 7. Why these technologies?
- **Python** runs repeatable ETL logic.
- **Pandas** cleans data, derives measures and aggregates results.
- **SQL** provides transparent, reusable answers to business questions.
- **SQLite** is a portable relational database requiring no separate server.
- **Power BI** is intended for interactive reports, slicers and cross-filtering.
- **DAX** defines reusable business measures.
- **Pytest** checks core pipeline and data expectations.

## 8. Project structure
```text
├── data/raw/             # Synthetic input CSV files
├── data/processed/       # Fact, dimensions, KPIs and SQLite DB
├── src/pipeline.py       # Python/Pandas ETL
├── sql/                  # Business analysis queries
├── powerbi/              # DAX measures and build guide
├── docs/dashboard/       # Two dashboard page previews
├── docs/charts/          # Standalone chart exports
├── docs/demo.gif         # Short walkthrough
├── tests/                # Pipeline tests
├── requirements.txt
└── README.md
```

## 9. Run locally
Python 3.9+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/pipeline.py
pytest -q
```

The pipeline writes `fact_sales.csv`, dimension tables, `monthly_kpis.csv` and `sales_analytics.db` into `data/processed/`.

## 10. SQL business questions
`sql/business_questions.sql` contains examples for executive KPIs, monthly trends, regional performance, category performance and top five products.

## 11. Data model
- **fact_sales:** transaction-level measures and product/region/date attributes.
- **dim_product:** product name, category and prices.
- **dim_region:** region lookup.
- **dim_date:** calendar attributes for time-based reporting.

A star-schema layout separates measurable sales events from descriptive dimensions and supports clearer reporting.

## 12. Testing and data quality
Tests validate pipeline execution, expected fact-table fields, positive revenue and twelve monthly KPI periods. The ETL removes duplicate order IDs, drops rows missing essential identifiers/dates and excludes non-positive quantities.

## 13. Business insights to investigate
- Does the region with the highest revenue also produce the highest gross profit?
- Which category contributes strong revenue but a lower profit margin?
- Are there months where revenue grows faster than profit?
- Which top products could be prioritised for inventory or promotion?

These are investigation prompts, not pre-written conclusions. Derive final insights from the displayed results.

## 14. Limitations and next steps
- Synthetic dataset; not real company data.
- Currency values are illustrative.
- Dashboard previews are static images/GIF.
- No native `.pbix` file is included; Power BI Desktop is required to build and save the interactive report.
- Future improvements: larger data volume, row-level security, incremental refresh and scheduled refresh.

**Portfolio project:** Business Intelligence & Data Analytics Platform
