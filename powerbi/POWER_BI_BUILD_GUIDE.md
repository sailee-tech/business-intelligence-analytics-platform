# Power BI Build Guide

1. Run `python src/pipeline.py`.
2. In Power BI Desktop select Get Data → Text/CSV and import `data/processed/fact_sales.csv`, `dim_product.csv`, `dim_region.csv`, `dim_date.csv`, and `monthly_kpis.csv`.
3. Create one-to-many relationships from each dimension to `fact_sales`: product ID, region and date.
4. Add measures from `DAX_MEASURES.md`.

## Page 1 — Executive Overview
- KPI cards: Total Revenue, Gross Profit, Profit Margin %, Total Orders.
- Line chart: Revenue by Month.
- Bar chart: Revenue by Region.
- Clustered columns: Revenue and Gross Profit by Category.
- Slicers: Date, Region, Category.

## Page 2 — Product & Region Analysis
- Bar chart: Top 5 Products by Revenue.
- Column chart: Gross Profit by Region.
- Clustered columns: Revenue and Gross Profit by Category.
- Slicers: Region, Category and Product.

## Theme
Deep purple `#38205F`, lavender `#7652A5`, teal `#29A697`, light canvas `#F5F3F8`.
The PNG and GIF previews are static. Functional slicers and cross-filtering require a report built and saved in Power BI Desktop as `.pbix`.
