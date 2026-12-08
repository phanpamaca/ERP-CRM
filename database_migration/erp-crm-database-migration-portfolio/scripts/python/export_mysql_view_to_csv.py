"""Export the MySQL reporting view to a CSV snapshot."""
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import URL, create_engine, text

mysql_url = URL.create(
    "mysql+pymysql",
    username=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    host=os.getenv("MYSQL_HOST", "localhost"),
    port=int(os.getenv("MYSQL_PORT", "3306")),
    database=os.getenv("MYSQL_DATABASE", "erp_crm"),
)

engine = create_engine(mysql_url)
output = Path(os.getenv("CSV_OUTPUT", "exports/final_dataset.csv"))
output.parent.mkdir(parents=True, exist_ok=True)

with engine.connect() as conn:
    df = pd.read_sql(text("SELECT * FROM vw_order_details"), conn)

df.to_csv(output, index=False)
print(f"Exported {len(df)} rows to {output.resolve()}")
