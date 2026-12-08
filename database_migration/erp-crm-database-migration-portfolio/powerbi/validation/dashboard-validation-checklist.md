# Power BI Dashboard Source Migration Checklist

## Before changing the source

- [ ] Save a separate PBIX backup.
- [ ] Record the current query names.
- [ ] Record existing Applied Steps.
- [ ] Record key measures and expected values.
- [ ] Record relationships and date-table configuration.

## After changing the source

- [ ] Keep the original fact query name (e.g. `final_dataset`) if possible.
- [ ] Confirm the new source preview contains rows.
- [ ] Confirm all expected columns are present.
- [ ] Confirm data types (date, whole number, decimal, text).
- [ ] Check every Applied Step for errors.
- [ ] Close & Apply and refresh.
- [ ] Confirm all report pages render.
- [ ] Check slicers, filters, drill-through, bookmarks, and relationships.
- [ ] Compare total orders and revenue with database results.
- [ ] Save the updated PBIX under a new filename.

## Suggested DAX checks

```dax
Validation Order Rows = COUNTROWS(final_dataset)

Validation Distinct Orders =
DISTINCTCOUNT(final_dataset[order_id])

Validation Revenue =
SUM(final_dataset[revenue])
```

Use the exact query and column names in your model. A visual showing blank values is a signal to inspect the query preview, relationships, filters, and measures; it is not proof by itself that the database connection failed.
