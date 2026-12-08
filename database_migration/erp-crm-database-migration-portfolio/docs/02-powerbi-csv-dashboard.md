# Stage 2 — Power BI dashboard using CSV

## Objective

Use a CSV extract of the ERP/CRM reporting dataset as the initial Power BI data source.

## Data source

The CSV should contain one row per order with columns such as:

- order_id
- order_date
- customer_id
- customer_name
- city
- email
- product_id
- product_name
- price
- quantity
- revenue

The CSV can be generated from the MySQL reporting view using `scripts/python/export_mysql_view_to_csv.py`, or supplied from an equivalent validated extract.

## Power BI workflow

1. Open Power BI Desktop.
2. Select **Get Data → Text/CSV**.
3. Select `final_dataset.csv`.
4. Choose **Transform Data** and confirm column names and data types.
5. Build or refresh visuals and measures.
6. Save the `.pbix` locally. Do not commit the PBIX unless you have reviewed its data, privacy, and file-size implications.

## Example measures

```dax
Total Revenue = SUM(final_dataset[revenue])

Order Count = DISTINCTCOUNT(final_dataset[order_id])

Units Sold = SUM(final_dataset[quantity])

Average Order Value =
DIVIDE([Total Revenue], [Order Count])

Customer Count =
DISTINCTCOUNT(final_dataset[customer_id])

Profit is not available in this sample unless cost data is added.
```

## Validation

Compare the Power BI order count and revenue total against SQL query results. Ensure `order_date` is typed as Date or Date/Time and `revenue` is numeric/decimal.
