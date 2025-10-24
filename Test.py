import sqlite3
import pandas as pd

conn = sqlite3.connect(":memory:")

df = pd.read_csv("orders.csv")
df.to_sql("orders", conn, index=False, if_exists="replace")

query = """
SELECT 
    order_date AS date,
    SUM(amount) AS amount
FROM orders
WHERE status = 'completed'
GROUP BY order_date
"""
report = pd.read_sql_query(query, conn)
report.to_csv("report.csv", index=False)

print(report)
