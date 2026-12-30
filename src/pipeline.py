from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

def run_pipeline():
    OUT.mkdir(parents=True, exist_ok=True)
    sales = pd.read_csv(RAW / "sales_transactions.csv", parse_dates=["order_date"])
    products = pd.read_csv(RAW / "products.csv")
    targets = pd.read_csv(RAW / "monthly_targets.csv")
    sales = sales.drop_duplicates(subset=["order_id"]).dropna(subset=["order_id", "order_date", "product_id"])
    sales = sales[sales.quantity > 0].copy()
    sales["revenue"] = (sales.quantity * sales.unit_price).round(2)
    sales["total_cost"] = (sales.quantity * sales.unit_cost).round(2)
    sales["gross_profit"] = (sales.revenue - sales.total_cost).round(2)
    sales["month"] = sales.order_date.dt.to_period("M").astype(str)
    dim_product = products.rename(columns={"list_price":"standard_price"})
    dim_region = pd.DataFrame({"region": sorted(sales.region.unique())})
    dim_region.insert(0,"region_key",range(1,len(dim_region)+1))
    dim_date = pd.DataFrame({"date":pd.date_range(sales.order_date.min(),sales.order_date.max())})
    dim_date["year"]=dim_date.date.dt.year
    dim_date["month_number"]=dim_date.date.dt.month
    dim_date["month_name"]=dim_date.date.dt.strftime("%b")
    dim_date["month"]=dim_date.date.dt.to_period("M").astype(str)
    for name,df in [("fact_sales",sales),("dim_product",dim_product),("dim_region",dim_region),("dim_date",dim_date)]:
        df.to_csv(OUT/f"{name}.csv",index=False)
    monthly=sales.groupby("month",as_index=False).agg(revenue=("revenue","sum"),gross_profit=("gross_profit","sum"),orders=("order_id","nunique"),units_sold=("quantity","sum"))
    target_month=targets.groupby("month",as_index=False).revenue_target.sum()
    monthly=monthly.merge(target_month,on="month",how="left")
    monthly["target_achievement_pct"]=(monthly.revenue/monthly.revenue_target*100).round(1)
    monthly.to_csv(OUT/"monthly_kpis.csv",index=False)
    with sqlite3.connect(OUT/"sales_analytics.db") as conn:
        sales.to_sql("fact_sales",conn,if_exists="replace",index=False)
        products.to_sql("dim_product",conn,if_exists="replace",index=False)
        targets.to_sql("monthly_targets",conn,if_exists="replace",index=False)
    return {"rows":len(sales),"revenue":round(float(sales.revenue.sum()),2)}
if __name__=="__main__": print(run_pipeline())
