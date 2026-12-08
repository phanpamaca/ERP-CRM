# ERP/CRM Database Migration & Power BI Modernization

**Portfolio project | SQLite → MySQL → Power BI CSV → Power BI MySQL → SQL Server**

This project documents an end-to-end data migration and business intelligence modernization workflow using a small synthetic ERP/CRM sales dataset. It demonstrates database migration, data validation, Power Query source changes, and report continuity across database platforms.

> **Portfolio transparency:** The MySQL → SQL Server migration was completed with SQL Server Migration Assistant (SSMA) and the migration report showed 100% success for 420 rows: 100 customers, 20 products, and 300 orders. The other stages are documented as reproducible workflows and should only be marked “completed” after you run and validate them in your own environment. No PBIX file, source database, or screenshots are included in this repository unless you add them.

## Project objectives

1. Move a relational ERP/CRM dataset from SQLite to MySQL.
2. Build and update a Power BI dashboard using a CSV extract.
3. Change the Power BI dashboard source from CSV to a MySQL view.
4. Migrate MySQL database objects and data to SQL Server.
5. Repoint the existing Power BI report from MySQL to SQL Server while preserving report design and measures.

## Architecture

```text
SQLite database
      |
      | Python / SQLAlchemy / pandas
      v
MySQL: erp_crm
      |
      | SQL view: vw_order_details
      +----------------------+
      |                      |
      v                      v
CSV extract              Power BI (MySQL)
      |                      |
      v                      |
Power BI (CSV) --------------+
      |
      | SSMA for MySQL
      v
SQL Server: ERP_CRM
      |
      | SQL view: erp_crm.vw_order_details
      v
Power BI (SQL Server)
```

The CSV stage is a reporting-source path from the same dataset; it is not a database migration into MySQL. The later source changes demonstrate how an existing Power BI report can move from file-based data to MySQL and then SQL Server.

## Dataset

Synthetic sample entities:

| Table | Purpose | Expected rows |
|---|---|---:|
| `customers` | Customer master data | 100 |
| `products` | Product catalog and unit prices | 20 |
| `orders` | Customer-product transactions | 300 |
| `vw_order_details` | Reporting view joining the three tables | 300 |

Core relationships:

- `orders.customer_id` → `customers.customer_id`
- `orders.product_id` → `products.product_id`

The reporting view exposes order, customer, product, quantity, price, and calculated revenue fields.

**Data note:** This is synthetic demonstration data. It is not real company or customer information. Dates and revenue are generated for portfolio demonstration and should not be represented as actual business performance.

## Technology stack

- SQLite
- MySQL 9.x / MySQL Workbench
- MySQL Connector/ODBC
- Python, pandas, SQLAlchemy, PyMySQL
- Microsoft Power BI Desktop / Power Query (M)
- SQL Server 2025 Developer Edition / SSMS
- SQL Server Migration Assistant (SSMA) for MySQL

Exact versions and connection settings may differ by machine. Do not commit passwords, connection strings containing secrets, or private customer data.

## Repository map

```text
erp-crm-database-migration-portfolio/
├── README.md
├── .gitignore
├── requirements.txt
├── docs/
│   ├── 01-sqlite-to-mysql.md
│   ├── 02-powerbi-csv-dashboard.md
│   ├── 03-powerbi-csv-to-mysql.md
│   ├── 04-mysql-to-sql-server.md
│   ├── 05-powerbi-mysql-to-sql-server.md
│   ├── validation-and-evidence.md
│   └── portfolio-case-study.md
├── scripts/
│   ├── python/
│   │   ├── migrate_sqlite_to_mysql.py
│   │   └── export_mysql_view_to_csv.py
│   ├── mysql/
│   │   └── create_reporting_view.sql
│   └── sqlserver/
│       ├── create_reporting_view.sql
│       └── validate_migration.sql
└── powerbi/
    ├── m-query/
    │   ├── csv-source.m
    │   ├── mysql-source.m
    │   └── sqlserver-source.m
    └── validation/
        └── dashboard-validation-checklist.md
```

## Quick start

### 1. Prepare the Python environment

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure connections securely

Set environment variables rather than placing credentials in source files.

PowerShell example:

```powershell
$env:MYSQL_HOST = "localhost"
$env:MYSQL_PORT = "3306"
$env:MYSQL_DATABASE = "erp_crm"
$env:MYSQL_USER = "erp_user"
$env:MYSQL_PASSWORD = "YOUR_PASSWORD"
```

For SQLite, set `SQLITE_PATH` to the path of your source `.db` file.

### 3. Run the SQLite-to-MySQL migration

```bash
python scripts/python/migrate_sqlite_to_mysql.py
```

The script expects the source SQLite database to contain `customers`, `products`, and `orders`. It loads parent tables before the child table and uses SQLAlchemy/pandas. Review the destination table definitions and constraints after loading; this starter migration script does not claim to reproduce every source constraint or index automatically.

### 4. Create the MySQL reporting view

Run `scripts/mysql/create_reporting_view.sql` in MySQL Workbench.

### 5. Export a CSV snapshot

```bash
python scripts/python/export_mysql_view_to_csv.py
```

The default output is `exports/final_dataset.csv`. The `exports/` folder is ignored by Git because generated data extracts should be reviewed before publishing.

### 6. Build or update the Power BI report

Use the M query examples in `powerbi/m-query/`. Preserve the existing query name (for example, `final_dataset`) when changing its source so visuals and measures have the best chance of remaining connected.

### 7. Migrate MySQL to SQL Server

Use SSMA for MySQL to convert/synchronize the schema and migrate data. The completed migration in this project used:

- MySQL source: `localhost:3306`, database `erp_crm`
- SQL Server instance: `Euroamerasia\CCTC`
- Destination database: `ERP_CRM`
- Destination schema: `erp_crm`

For a different computer, use that computer's actual SQL Server instance name. Do not copy the example instance name blindly.

### 8. Validate

Run `scripts/sqlserver/validate_migration.sql` in SSMS. Expected counts for the sample dataset are 100 customers, 20 products, and 300 orders.

## Key migration considerations

- Back up source data before migration.
- Load customers and products before orders when foreign keys are enforced.
- Do not use pandas `if_exists="replace"` on production tables: it can drop and recreate tables, losing keys, indexes, and constraints.
- Confirm date, decimal, integer, null, and text types after migration.
- Compare row counts and business totals between source and destination.
- A successful SSMA row migration does not by itself prove every constraint, index, or report measure is correct.
- SQL Server schema names are distinct from database names. This project uses database `ERP_CRM` and schema `erp_crm`.
- Power BI source changes can break Navigation steps, column types, relationships, or DAX if names/types differ. Validate every report page after refresh.

## Portfolio evidence to add

Add your own screenshots to `docs/evidence/` (create the folder) after removing credentials and sensitive information:

1. SQLite source tables and row counts.
2. MySQL tables and row counts.
3. Power BI dashboard using CSV.
4. Power Query source changed from CSV to MySQL.
5. MySQL-to-SQL Server SSMA conversion and synchronization.
6. SSMA data migration report.
7. SQL Server row-count and relationship validation.
8. Power BI report refreshed from SQL Server.

Only label a stage completed when you have evidence that it ran successfully.

## Suggested resume bullet

- Built and documented an end-to-end synthetic ERP/CRM data modernization workflow spanning SQLite, MySQL, CSV-based Power BI reporting, and SQL Server; used Python/SQLAlchemy, Power Query, SSMA, and SQL validation to transfer and verify relational data while maintaining an existing BI report structure.

Adjust this bullet to match only the stages you personally executed and validated.
