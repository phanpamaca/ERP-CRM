"""Starter migration: SQLite tables -> MySQL.

Expected source tables: customers, products, orders.
Set SQLITE_PATH and MySQL connection environment variables before running.

This script transfers rows; it is not a complete schema/constraint migration.
Create destination tables and constraints deliberately for production use.
"""
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import URL, create_engine, text

sqlite_path = os.getenv("SQLITE_PATH", "data/erp_crm.sqlite")
if not Path(sqlite_path).exists():
    raise FileNotFoundError(
        f"SQLite database not found: {sqlite_path}. Set SQLITE_PATH to your .db file."
    )

mysql_url = URL.create(
    "mysql+pymysql",
    username=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    host=os.getenv("MYSQL_HOST", "localhost"),
    port=int(os.getenv("MYSQL_PORT", "3306")),
    database=os.getenv("MYSQL_DATABASE", "erp_crm"),
)

sqlite_engine = create_engine(f"sqlite:///{Path(sqlite_path).resolve().as_posix()}")
mysql_engine = create_engine(mysql_url)

# Read source tables and load parent tables before orders.
table_order = ["customers", "products", "orders"]

with sqlite_engine.connect() as source_conn, mysql_engine.begin() as target_conn:
    for table in table_order:
        df = pd.read_sql(text(f"SELECT * FROM {table}"), source_conn)
        print(f"{table}: read {len(df)} rows")
        # This starter assumes destination tables already exist with suitable
        # types/keys. Append avoids dropping the destination schema.
        df.to_sql(table, target_conn, if_exists="append", index=False)
        print(f"{table}: loaded {len(df)} rows")

print("Transfer finished. Run validation queries and inspect constraints.")
