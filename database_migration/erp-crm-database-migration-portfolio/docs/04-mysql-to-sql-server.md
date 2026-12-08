# Stage 4 — Migrate MySQL database to SQL Server

## Objective

Migrate the MySQL `erp_crm` database objects and records into SQL Server database `ERP_CRM`.

## Tools

- SQL Server Migration Assistant (SSMA) for MySQL
- MySQL ODBC driver (64-bit, compatible with SSMA)
- SQL Server Management Studio (SSMS)

## Environment used in the completed migration

| Setting | Value |
|---|---|
| MySQL host | localhost |
| MySQL port | 3306 |
| MySQL database | erp_crm |
| MySQL user | erp_user |
| SQL Server instance | `Euroamerasia\CCTC` |
| SQL Server authentication | Windows |
| SQL Server database | ERP_CRM |
| Destination schema | erp_crm |

These are environment-specific values. Use your own server and credentials on another machine.

## High-level SSMA procedure

1. Back up MySQL.
2. Install SSMA for MySQL and the required MySQL ODBC driver.
3. Create the destination SQL Server database `ERP_CRM`.
4. Create an SSMA project targeting the installed SQL Server version.
5. Connect SSMA to MySQL and load the `erp_crm` database metadata.
6. Connect SSMA to the on-premises SQL Server instance.
7. Convert the MySQL schema.
8. Synchronize converted objects into SQL Server.
9. Verify the destination objects under `ERP_CRM` → `erp_crm`.
10. Run **Migrate Data** for customers, products, and orders.
11. Validate row counts, relationships, and the reporting view.

## Actual migration result recorded

The SSMA Data Migration Report showed:

| Source table | Total rows | Migrated rows | Success |
|---|---:|---:|---:|
| customers | 100 | 100 | 100% |
| orders | 300 | 300 | 100% |
| products | 20 | 20 | 100% |
| **Total** | **420** | **420** | **100%** |

This is evidence of successful row transfer for the three tables. Separately validate constraints, view functionality, and report calculations.

## Schema naming

The destination is a SQL Server database named `ERP_CRM`, with a schema named `erp_crm`. Fully qualified object names therefore look like:

```sql
ERP_CRM.erp_crm.customers
ERP_CRM.erp_crm.orders
ERP_CRM.erp_crm.products
ERP_CRM.erp_crm.vw_order_details
```

In T-SQL, use `[erp_crm].[customers]` etc. after selecting the `ERP_CRM` database.
