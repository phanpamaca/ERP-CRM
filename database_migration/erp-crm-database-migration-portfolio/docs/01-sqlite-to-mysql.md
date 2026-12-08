# Stage 1 — SQLite to MySQL

## Objective

Move the relational ERP/CRM sample dataset from a local SQLite database into a MySQL database named `erp_crm`.

## Source and destination

- Source: SQLite file containing `customers`, `products`, and `orders`.
- Destination: MySQL server, database `erp_crm`.
- Tables: customers (100), products (20), orders (300), assuming the expected sample dataset is used.

## Procedure

1. Back up the SQLite file.
2. Create the MySQL database and a dedicated migration/application user.
3. Set connection details as environment variables.
4. Run `scripts/python/migrate_sqlite_to_mysql.py`.
5. Validate row counts in MySQL.
6. Inspect primary keys, foreign keys, indexes, and data types. Recreate any constraints not carried across by the pandas load.
7. Compare important totals between SQLite and MySQL.

## Validation SQL (MySQL)

```sql
USE erp_crm;

SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'orders', COUNT(*) FROM orders;
```

Expected: 100, 20, and 300 for the sample dataset.

## Important implementation note

The provided Python script is a data-transfer starter, not a full schema-conversion utility. `DataFrame.to_sql()` does not automatically preserve all SQLite primary keys, foreign keys, indexes, triggers, or constraints. For a robust migration, create the MySQL schema explicitly first, then load data in dependency order and validate constraints.
