# Dubai Residential Market Analysis (2018-2025)

**Business problem:** developers and brokerages need to know where demand sits, how the off-plan / ready mix is shifting, and how far prices have moved by community, so they can plan inventory, pricing and sales effort.

## Data
- [Dubai residential property sales by area and month](https://github.com/buydubaiio/dubai-property-sales) by [BUY DUBAI](https://buydubai.io/), licensed CC BY 4.0, aggregated from Dubai Land Department open data. This repo contains an unmodified copy.
- 13,885 rows, 657,582 sales, 116 master projects, Jan 2018 to Jan 2026. Analysis uses the full years 2018-2025.

## Tools
Python, Pandas, SQL (SQLite), Matplotlib. DAX measures are provided for a Power BI model.

## Validation
No duplicate grain, missing or non-positive values; publisher's 3-sale minimum holds; every full year has 12 months; SQL totals reconcile to the source.

## Key insights
| KPI | 2021 | 2025 |
|---|---:|---:|
| Registered sales | 46,153 | 181,488 |
| Sales value (AED bn) | 83.2 | 382.0 |
| Off-plan share | 47.4% | 72.2% |
| Weighted AED per sq ft | 1,176 | 1,869 |

- 2025 sales rose 17.6% on 2024; value rose 21.7%.
- All 69 comparable segments (same project, property type and sale type, at least 100 sales in both years) had a higher price per sq ft in 2025 than in 2021. Median change: +67%; range: about +13% to +250%.
- The top 10 master projects made up 46.9% of 2025 sales; Jumeirah Village Circle alone 11.4%.

![Sales volume](charts/01_sales_volume.png)
![Price per sq ft](charts/02_price_per_sqft.png)
![Top projects](charts/03_top_projects_2025.png)

## Recommendations
1. **Brokerages:** organise sales capacity and training around off-plan, now about 7 in 10 sales.
2. **Marketing:** prioritise the highest-volume communities, then test cost per lead in each before scaling.
3. **Pricing teams:** use segment comparables, not a city average, because price growth varies widely.
4. **Developers and lenders:** monitor off-plan dependence and handover supply as a concentration risk.

## Business value
Gives a repeatable view for allocating agents and budget, checking asking prices and tracking market mix.

## Limitations
- Third-party aggregate, not an official DLD product.
- Cells with fewer than 3 sales are excluded at source.
- Price per sq ft is a sales-weighted average of monthly medians, not a true median.
- Nominal prices; within-project mix can still affect comparisons.
- The analysis is descriptive and does not forecast.

## Run
```bash
pip install -r requirements.txt
python src/analysis.py
```

## Conclusion
Volume, value and price per sq ft all rose strongly from 2021 to 2025, with demand moving toward off-plan.
