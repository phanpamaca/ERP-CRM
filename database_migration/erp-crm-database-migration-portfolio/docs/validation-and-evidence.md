# Validation and Evidence Checklist

Use this checklist to record actual test results. Do not mark a check complete until it has been run.

## Database validation

- [ ] SQLite source row counts recorded.
- [ ] MySQL destination row counts match SQLite.
- [ ] MySQL primary keys and foreign keys inspected.
- [ ] MySQL reporting view returns expected rows.
- [x] SSMA report recorded 100 customers, 300 orders, and 20 products migrated (100% per table).
- [ ] SQL Server row counts independently checked in SSMS.
- [ ] SQL Server foreign keys inspected.
- [ ] SQL Server reporting view tested.
- [ ] Revenue and order totals compared between MySQL and SQL Server.

## Power BI validation

- [ ] CSV report visuals validated.
- [ ] CSV-to-MySQL source replacement validated.
- [ ] MySQL-to-SQL Server source replacement validated.
- [ ] Existing query names preserved where possible.
- [ ] Measures return expected values.
- [ ] Relationships and date table are valid.
- [ ] Slicers and filters behave correctly.
- [ ] All report pages reviewed after refresh.

## Suggested SQL checks

### SQL Server counts

```sql
USE ERP_CRM;
GO

SELECT 'customers' AS table_name, COUNT(*) AS total_rows
FROM erp_crm.customers
UNION ALL
SELECT 'products', COUNT(*) FROM erp_crm.products
UNION ALL
SELECT 'orders', COUNT(*) FROM erp_crm.orders;
```

### SQL Server foreign keys

```sql
USE ERP_CRM;
GO

SELECT
    fk.name AS foreign_key_name,
    OBJECT_SCHEMA_NAME(fk.parent_object_id) AS child_schema,
    OBJECT_NAME(fk.parent_object_id) AS child_table,
    COL_NAME(fkc.parent_object_id, fkc.parent_column_id) AS child_column,
    OBJECT_SCHEMA_NAME(fk.referenced_object_id) AS parent_schema,
    OBJECT_NAME(fk.referenced_object_id) AS parent_table,
    COL_NAME(fkc.referenced_object_id, fkc.referenced_column_id) AS parent_column
FROM sys.foreign_keys AS fk
JOIN sys.foreign_key_columns AS fkc
    ON fk.object_id = fkc.constraint_object_id
WHERE OBJECT_SCHEMA_NAME(fk.parent_object_id) = 'erp_crm';
```

### Reporting view

```sql
USE ERP_CRM;
GO

SELECT TOP (10) *
FROM erp_crm.vw_order_details;

SELECT
    COUNT(*) AS order_rows,
    SUM(revenue) AS total_revenue,
    AVG(CAST(revenue AS decimal(18,2))) AS average_order_revenue
FROM erp_crm.vw_order_details;
```

## Evidence folder

Create `docs/evidence/` and add sanitized screenshots. Hide usernames, passwords, private paths, and any real customer information before publishing.
