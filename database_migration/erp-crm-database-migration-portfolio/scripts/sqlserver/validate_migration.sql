USE ERP_CRM;
GO

-- 1. Verify table row counts.
SELECT 'customers' AS table_name, COUNT(*) AS total_rows
FROM erp_crm.customers
UNION ALL
SELECT 'products', COUNT(*) FROM erp_crm.products
UNION ALL
SELECT 'orders', COUNT(*) FROM erp_crm.orders;
GO

-- 2. Inspect foreign keys.
SELECT
    fk.name AS foreign_key_name,
    OBJECT_NAME(fk.parent_object_id) AS child_table,
    OBJECT_NAME(fk.referenced_object_id) AS parent_table
FROM sys.foreign_keys AS fk
WHERE OBJECT_SCHEMA_NAME(fk.parent_object_id) = 'erp_crm';
GO

-- 3. Test reporting view.
SELECT TOP (10) *
FROM erp_crm.vw_order_details;
GO

-- 4. Compare report-level totals.
SELECT
    COUNT(*) AS order_rows,
    COUNT(DISTINCT order_id) AS distinct_orders,
    SUM(revenue) AS total_revenue,
    AVG(CAST(revenue AS decimal(18,2))) AS average_order_revenue
FROM erp_crm.vw_order_details;
GO
