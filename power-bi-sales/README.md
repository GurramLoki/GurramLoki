# Sales Lens | Power BI sales dashboard

**Was the busiest month also the most profitable?** May led on revenue (₹155,000) and gross profit (₹43,260). April had the highest margin. For every ₹100 sold, April kept ₹34.07 after product costs, compared with ₹27.91 in May.

![Static summary of revenue by month and margin by product](overview.svg)

## Explore the report

1. [Download the profile repository](https://github.com/GurramLoki/GurramLoki/archive/refs/heads/main.zip) and extract it. Keep both Sales folders beside [Sales.pbip](Sales.pbip).
2. Open **power-bi-sales/Sales.pbip** in Power BI Desktop with project support enabled. Select **Refresh** to load the embedded sample.
3. Check the four cards against the summary above. Select **Chennai** in City. Revenue should change to ₹178,800 and gross margin to 33.2%.
4. Clear City and select **Webcam**. Compare its ₹244,200 revenue with ₹33,300 gross profit. Then select **USB hub** alone. It earned ₹62,400 gross profit on ₹117,000 revenue.

## What I would investigate

Test offering a USB hub alongside a webcam. Each hub adds ₹480 gross profit at the sample price, before discounts. Track bundle uptake and gross profit per order in a pilot. These monthly totals cannot show whether customers already buy both together.

## How it works

The [72 sample rows](sales.csv) come from [Sales Lens in Python](https://github.com/GurramLoki/python-sales-data-analysis/blob/main/sample.csv). Each row records units, unit price and unit cost for one city, product and month. All amounts are INR. The [model](Sales.SemanticModel/model.bim) embeds the same data with dates reduced to YYYY-MM. Editing the CSV alone will not update the model.

| Measure | DAX |
| --- | --- |
| Revenue | `SUMX(Sales, Sales[Quantity] * Sales[Price])` |
| Gross Profit | `SUMX(Sales, Sales[Quantity] * (Sales[Price] - Sales[Cost]))` |
| Margin | `DIVIDE([Gross Profit], [Revenue])` |
| Units Sold | `SUM(Sales[Quantity])` |

Dividing totals gives larger sales their correct weight. Averaging the four product percentages would overstate the overall margin.

The image is a static summary. The Power BI project source has been checked against the CSV but has not been opened in Desktop.
