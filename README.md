# Grocery store sales: which stores sell more, and why

A popular "Blinkit sales" practice file has a hidden problem: its Sales column isn't sales. This project proves it, goes back to the original data and answers the real question.

![Dashboard](images/dashboard.png)

> Practice project on public data. Not Blinkit company data.

**Interactive version:** download [`dashboard.html`](dashboard.html) and open it in a browser. Click any bar to filter.

## The problem with the file

The Blinkit-labelled file has the same 8,523 rows as the public Big Mart dataset. They were matched by product and store. In **99.9% of rows, "Sales" is the product's list price**. The real sales column was left out.

So a dashboard on that file adds up price tags. That is why every store seemed to average about 141. The first version of this project made that mistake too.

## What the real sales show

**Store format matters most.**

| Store format | Stores | Sales per product listed | Units per product (estimate) |
|---|---|---|---|
| Supermarket Type3 | 1 | 3,694 | 26.6 |
| Supermarket Type1 | 6 | 2,316 | 16.3 |
| Supermarket Type2 | 1 | 1,995 | 13.9 |
| Grocery store | 2 | 340 | 2.4 |

**City tier is a false lead.** Tier 1 looks weakest, but only because one of its three stores is a small grocery store. Without it, Tier 1 (2,313 per product) is level with Tier 2 (2,324).

**Higher prices don't reduce units.** Products under 70 sell about 15.1 units each, and products over 200 sell about 15.5. Sales per product rise with price.

## Recommendations

- Find out what the Type3 store does differently before copying it. It is only one store.
- Judge stores by sales per product, because the grocery stores list about 40% fewer products.
- Don't choose locations by city tier on this evidence.

## Limits

- Ten stores only. Type2 and Type3 results each describe a single store.
- Units are estimated as sales ÷ list price.
- There are no dates, costs or profit in the data.

## Files

| Path | What it is |
|---|---|
| [`analysis.py`](analysis.py) | The check, the analysis and the dashboard |
| [`data/`](data) | Both files: the Blinkit-labelled one and the original Big Mart data |
| [`results/`](results) | Summary tables |
| [`old-power-bi/`](old-power-bi) | The first Power BI version. It uses list prices as sales |

Run it: `pip install -r requirements.txt`, then `python analysis.py`

**Data:** Big Mart sales practice dataset (originally from Analytics Vidhya), from a [public copy](https://github.com/shivanshjayara/BigMart_Sales_Prediction).

**Tools:** Python (pandas), HTML/JavaScript dashboard, Power BI (first version)
