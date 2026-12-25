"""Compare the Blinkit-labelled file with its source, then analyse real sales and build dashboard.html."""
from pathlib import Path

import pandas as pd

from dashboard import build

ROOT = Path(__file__).parent

df = pd.read_csv(ROOT / "data/big_mart_sales.csv")
labelled = pd.read_excel(ROOT / "data/blinkit_labelled_file.xlsx")

# Is "Sales" in the Blinkit-labelled file really sales?
both = df.merge(labelled, left_on=["Item_Identifier", "Outlet_Identifier"], right_on=["Item Identifier", "Outlet Identifier"])
same = ((both["Item_MRP"] - both["Sales"]).abs() < 0.001).mean()
print(f"{len(both)} rows matched. 'Sales' equals list price in {same:.1%} of them.")

df["Fat content"] = df["Item_Fat_Content"].replace({"LF": "Low Fat", "low fat": "Low Fat", "reg": "Regular"})
df = df.rename(columns={"Item_Type": "Category", "Outlet_Type": "Store type", "Outlet_Location_Type": "City tier", "Item_Outlet_Sales": "Sales"})
df["Store"] = df["Outlet_Identifier"] + " (" + df["Store type"].str.replace("Supermarket ", "") + ")"
df["Units"] = df["Sales"] / df["Item_MRP"]                     # estimate: sales divided by list price
df["Price band"] = pd.cut(df["Item_MRP"], [0, 70, 130, 200, 300], labels=["Under 70", "70 to 130", "130 to 200", "Over 200"])


def summary(col):
    g = df.groupby(col, observed=True).agg(Stores=("Outlet_Identifier", "nunique"), Products=("Sales", "size"), Sales=("Sales", "sum"), Units=("Units", "sum"))
    g["Sales per product"] = g["Sales"] / g["Products"]
    g["Sales per store"] = g["Sales"] / g["Stores"]
    g["Units per product"] = g["Units"] / g["Products"]
    return g.sort_values("Sales", ascending=False).round(1)


for col in ["Store type", "City tier", "Store", "Category", "Price band"]:
    summary(col).to_csv(ROOT / f"results/by_{col.lower().replace(' ', '_')}.csv")
    print(summary(col).to_string())
print(df.groupby(["City tier", "Store type"])["Sales"].agg(["size", "sum", "mean"]).round(0), df["Sales"].sum())

build(df, ["Store type", "City tier", "Category", "Fat content", "Price band", "Store"], ["Sales", "Units"], {
    "title": "Grocery store sales: which stores sell more, and why", "currency": "",
    "sub": "Big Mart public practice data: 10 stores, 1,559 products. This is the source of the popular \"Blinkit\" practice file. It is not Blinkit company data. Click any bar to filter.",
    "filters": ["Store type", "City tier", "Category", "Price band", "Fat content"],
    "kpis": [{"label": "Total sales", "f": "money", "m": ["Sales"]}, {"label": "Sales per product listed", "f": "int", "m": ["Sales", "n"]},
             {"label": "Units per product (estimate)", "f": "dec", "m": ["Units", "n"]}, {"label": "Product listings", "f": "int", "m": ["n"]}],
    "charts": [{"type": "bar", "dim": "Store", "title": "Sales per product listed, by store", "f": "int", "m": ["Sales", "n"], "w": 3},
               {"type": "bar", "dim": "Store", "title": "Total sales by store", "f": "money", "m": ["Sales"], "w": 3},
               {"type": "bar", "dim": "Category", "title": "Total sales by category", "f": "money", "m": ["Sales"], "w": 3, "top": 10},
               {"type": "bar", "dim": "Category", "title": "Sales per product listed, by category", "f": "int", "m": ["Sales", "n"], "w": 3, "top": 10},
               {"type": "bar", "dim": "City tier", "title": "Sales per product listed, by city tier", "f": "int", "m": ["Sales", "n"], "w": 2},
               {"type": "bar", "dim": "Price band", "title": "Sales per product listed, by price", "f": "int", "m": ["Sales", "n"], "w": 2, "order": "name"},
               {"type": "bar", "dim": "Price band", "title": "Units per product, by price", "f": "dec", "m": ["Units", "n"], "w": 2, "order": "name"}],
    "findings": ["The \"Sales\" column in the popular Blinkit practice file is really the product's list price: it matches in 99.9% of rows. Dashboards built on it add up price tags, so this one uses the original sales figures.",
                 "Store format matters most. The one Type3 supermarket sells 3,694 per product listed. The two grocery stores sell 340, about eleven times less.",
                 "The six Type1 supermarkets are close to each other, between 2,192 and 2,439 per product, whichever city tier they are in.",
                 "Tier 1 looks weak (1,877 per product) because one of its three stores is a small grocery store. Without it, Tier 1 is level with Tier 2.",
                 "Expensive products don't sell fewer units, so higher prices bring in more sales per product.",
                 "With only one Type2 and one Type3 store, those two results describe single stores and may not hold for the format."]}, ROOT / "dashboard.html")
