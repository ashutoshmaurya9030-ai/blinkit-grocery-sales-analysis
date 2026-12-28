# BlinkIT Grocery Sales Analysis

**Tool used:** Python (pandas) and Excel

## 1. Project overview
This project reviews recorded grocery sales across item types, products, outlets, location tiers, outlet sizes and customer ratings. It helps a retail manager compare product mix and outlet performance using the fields available in the supplied data.

## 2. Dataset
The source contains 8,523 rows and 12 columns. It has no transaction date, so a monthly sales trend cannot be calculated. It also has no cost/profit, order status, payment, customer ID, returns or quantity fields. Sales are labeled in dataset units because the source does not document a currency.

## 3. Data preparation
- Checks done: checked missing values, exact duplicate rows, numeric values below zero, distinct category labels and data types. Found 0 exact duplicate rows and 1,463 missing Item Weight values.
- Fields created: standardized Item Fat Content variants (LF/low fat to Low Fat and reg to Regular), Weight Imputation Flag, Fat Label Standardized Flag, Outlet Age at 2022 and Sales per Record.
- Missing weights were filled with the median for the same Item Identifier when available, then the Item Type median. The original workbook is preserved unchanged in `data/`.
- No rows were removed. No negative values were found in numeric fields.

## 4. KPI definitions
- Total Sales = sum of the source `Sales` field (1,201,681.5 dataset units).
- Sales Records = count of source rows (8,523). This is not an order count.
- Average Rating = arithmetic mean of `Rating` (3.97 out of 5).
- Average Sales per Record = Total Sales / Sales Records (141.0 dataset units per row).

## 5. Dashboard preview
![BlinkIT dashboard](screenshots/dashboard.png)

## 6. Key findings
1. Total recorded sales are 1,201,681.5 dataset units across 8,523 records. Average sales per record are 141.0.
2. Fruits and Vegetables lead item-type sales at 178,124.1 (14.8%); Snack Foods are second at 175,433.9 (14.6%).
3. Outlet OUT035 has the highest recorded sales total at 133,103.9. Outlet totals are close among the eight outlets with 926 to 935 records.
4. Tier 3 contributes 39.3% of sales and 39.3% of records. Average sales per record are similar across tiers.
5. Average rating is 3.97 out of 5. Item visibility has a near-zero linear correlation with sales (-0.001) in this dataset; this does not show that visibility has no effect in other settings.

## 7. Recommendations
1. Protect availability for Fruits and Vegetables and Snack Foods, which together contribute 29.4% of recorded sales. Review stockouts before changing assortment.
2. Compare the operating practices of the leading outlet with other outlets before reallocating resources. The top outlet leads, but most outlet totals are tightly clustered and record counts vary.
3. Collect missing product weights at source, standardize fat-content labels and resolve Outlet Size inconsistencies for OUT010, OUT017, OUT045. Add transaction date, quantity, cost, order status and return reason to future extracts to support trend, profit and service analysis.

## 8. How to use the dashboard
Open `dashboard/BlinkIT_Grocery_Sales_Dashboard.xlsx`. Choose All or a location tier from the Dashboard tab's Location tier filter to update the four KPI cards. Charts summarize all records. The Clean Data tab has Excel table filters for product and outlet fields.

## 9. Limitations
The source cannot support monthly trend, profit margin, return/cancellation rate, payment analysis, customer behavior or units-sold claims. Sales per record is only a row-level average, not basket size. Outlet age uses 2022 as a reference year because the data file does not provide a reporting date. Relationships are descriptive and do not establish causation.

## Repository structure
```text
BlinkIT_Grocery_Sales_Project/
├── README.md
├── analysis.py
├── data/
│   ├── BlinkIT_Grocery_Data_Original.xlsx
│   └── BlinkIT_Grocery_Data_Cleaned.xlsx
├── dashboard/
│   └── BlinkIT_Grocery_Sales_Dashboard.xlsx
└── screenshots/
    ├── dashboard.png
    └── dashboard.pdf
```

## Upload to GitHub
Create one **public** repository named `blinkit-grocery-sales-analysis`. Upload the contents of this project folder with the folder structure above, commit in several clear steps, and submit the repository's main page link. Open the link in an incognito window to confirm it is public. Do not submit a Drive/OneDrive link or a link to one file.
