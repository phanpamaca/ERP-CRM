# Case Study — ERP/CRM Database Migration and Power BI Modernization

## Business scenario

A small ERP/CRM reporting solution initially relied on a local relational database and CSV extracts. As the reporting workflow matured, the data source was moved to MySQL and later to SQL Server. The objective was to modernize the data platform while retaining the existing Power BI dashboard experience.

## My role

Designed and documented a sample end-to-end migration workflow using Python, SQL, MySQL Workbench, SSMA, SSMS, and Power BI. The dataset is synthetic and was created for learning and portfolio demonstration.

## Challenges addressed

1. Moving relational data while respecting parent-child table dependencies.
2. Replacing file-based Power BI sources without rebuilding the report.
3. Maintaining consistent column names and data types across connectors.
4. Converting MySQL database objects to SQL Server database/schema objects.
5. Verifying record counts and the reporting layer after migration.

## Solution

- Used Python, pandas, and SQLAlchemy as the SQLite-to-MySQL migration approach.
- Used a CSV extract as an initial Power BI source.
- Created a MySQL reporting view to provide a consistent, joined dataset.
- Repointed the Power BI query to the MySQL view while retaining the original query contract.
- Used SSMA for MySQL to convert and synchronize schema objects and migrate records to SQL Server.
- Planned/implemented a Power BI source change to SQL Server using the migrated reporting view.

## Verified outcome

The SSMA migration report recorded 420 of 420 rows migrated successfully:

- 100 customers
- 20 products
- 300 orders

The SQL Server metadata check also confirmed the presence of the three tables and `vw_order_details` under schema `erp_crm`.

Power BI refresh and visual validation should be recorded separately after completing the final source replacement and report checks.

## Skills demonstrated

- Relational database concepts
- Data migration planning
- Python and pandas
- SQLAlchemy
- MySQL and SQL Server
- SQL views and joins
- Power Query (M)
- Power BI data-source management
- Row-count and referential-integrity validation
- Technical documentation

## Lessons learned

- A database name and a SQL Server schema name are different concepts.
- A successful row migration report should be followed by independent data and constraint checks.
- Power BI query names, column names, data types, and relationships are important contracts when replacing data sources.
- Keeping a backup PBIX and validating each stage reduces the risk of breaking an existing dashboard.
