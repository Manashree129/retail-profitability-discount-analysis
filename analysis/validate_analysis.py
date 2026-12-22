"""Rebuild source-backed summaries from the supplied Excel workbook (read-only)."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis"
df = pd.read_excel(ROOT / "dashboard/Global_Superstore_Sales_Dashboard.xlsx", sheet_name="superstore")
# Reproduce the original workbook's discount-band boundaries instead of inventing new ones.
df["band"] = pd.cut(df["Discount"], [-0.000001, 0, .20, .50, 1], labels=["No Discount", "Low", "Medium", "High"]).astype(str)
df["loss_line"] = (df["Profit"] < 0).astype(int)
assert (df["band"] == df["Discount Band"]).all(), "Discount-band mismatch"
assert df["Row.ID"].is_unique and df[["Sales","Profit","Discount"]].notna().all().all()
def aggregate(keys):
    g = df.groupby(keys, observed=True, sort=True).agg(
        sales=("Sales","sum"), profit=("Profit","sum"), lines=("Row.ID","size"),
        loss_lines=("loss_line","sum"), discount_total=("Discount","sum")
    ).reset_index()
    return g
# These mutually exclusive groups are the source of the new workbook's formulas.
source = aggregate(["Market","Category","Sub.Category","band"])
assert source["lines"].sum() == len(df)
assert abs(source.sales.sum()-df.Sales.sum()) < .01
assert abs(source.profit.sum()-df.Profit.sum()) < .01
source.to_csv(OUT/"source_summary.csv", index=False, float_format="%.10f")
def summary(keys, filename):
    g=aggregate(keys)
    g["profit_margin"]=g["profit"]/g["sales"].where(g["sales"]!=0)
    g["average_line_discount"]=g["discount_total"]/g["lines"]
    g["review"] = g["profit"].map(lambda p:"Review loss" if p<0 else "Monitor")
    g.sort_values("profit").to_csv(OUT/filename, index=False, float_format="%.10f")
summary(["band"], "discount_summary.csv")
summary(["Category","Sub.Category"], "product_summary.csv")
summary(["Market"], "market_summary.csv")
summary(["Market","Sub.Category","band"], "review_candidates.csv")
metrics={"rows":len(df),"orders":int(df["Order.ID"].nunique()),"customers":int(df["Customer.ID"].nunique()),
         "sales":float(df.Sales.sum()),"profit":float(df.Profit.sum()),"loss_lines":int(df.loss_line.sum()),
         "zero_sales_lines":int((df.Sales==0).sum()),"negative_delivery_days":int((df["Delivery Days"]<0).sum()),
         "start":str(df["Order.Date"].min().date()),"end":str(df["Order.Date"].max().date()),
         "source_group_count":len(source)}
(OUT/"source_checks.json").write_text(json.dumps(metrics,indent=2)+"\n")
print(json.dumps(metrics,indent=2))
