import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.pipeline import run_pipeline, OUT

def test_pipeline_returns_data():
    result=run_pipeline()
    assert result["rows"] > 0 and result["revenue"] > 0

def test_fact_columns_and_positive_revenue():
    run_pipeline()
    df=pd.read_csv(OUT/"fact_sales.csv")
    assert {"order_id","order_date","revenue","gross_profit","region"} <= set(df.columns)
    assert (df.revenue > 0).all()

def test_monthly_kpis_cover_year():
    run_pipeline()
    assert len(pd.read_csv(OUT/"monthly_kpis.csv")) == 12
