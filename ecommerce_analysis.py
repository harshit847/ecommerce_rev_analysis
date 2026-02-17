import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    signup_date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL,
    cost REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    order_date TEXT
)
""")

cursor.executemany("""
INSERT OR IGNORE INTO customers VALUES (?,?,?,?)
""", [
    (1,'Aman','Delhi','2023-01-10'),
    (2,'Riya','Mumbai','2023-02-15'),
    (3,'Kabir','Pune','2023-03-05'),
    (4,'Neha','Delhi','2023-03-20'),
    (5,'Arjun','Bangalore','2023-04-02')
])

cursor.executemany("""
INSERT OR IGNORE INTO products VALUES (?,?,?,?,?)
""", [
    (101,'Laptop','Electronics',50000,40000),
    (102,'Phone','Electronics',20000,15000),
    (103,'Shoes','Fashion',3000,2000),
    (104,'Watch','Accessories',5000,3500),
    (105,'Headphones','Electronics',4000,2500)
])

cursor.executemany("""
INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?)
""", [
    (1,1,101,1,'2024-01-05'),
    (2,2,102,2,'2024-01-10'),
    (3,3,103,3,'2024-02-12'),
    (4,1,102,1,'2024-02-18'),
    (5,4,105,2,'2024-03-01'),
    (6,5,101,1,'2024-03-10'),
    (7,2,104,2,'2024-03-15'),
    (8,3,102,1,'2024-04-05'),
    (9,4,103,2,'2024-04-12'),
    (10,1,105,3,'2024-04-18')
])

conn.commit()

total_query = """
SELECT SUM(o.quantity * p.price) AS total_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
"""

total_df = pd.read_sql_query(total_query, conn)

print("\n===== TOTAL REVENUE =====")
print(total_df)

monthly_query = """
SELECT substr(o.order_date,1,7) AS month,
SUM(o.quantity * p.price) AS revenue,
SUM(o.quantity * (p.price - p.cost)) AS profit
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY month
ORDER BY month
"""

monthly_df = pd.read_sql_query(monthly_query, conn)

monthly_df["revenue_growth_%"] = monthly_df["revenue"].pct_change() * 100
monthly_df["profit_growth_%"] = monthly_df["profit"].pct_change() * 100

print("\n===== MONTHLY PERFORMANCE =====")
print(monthly_df)

monthly_df["revenue_3_month_avg"] = monthly_df["revenue"].rolling(3).mean()

plt.figure(figsize=(10,6))

plt.plot(
    monthly_df["month"],
    monthly_df["revenue"],
    marker="o",
    linestyle="-",
    label="Revenue"
)

plt.plot(
    monthly_df["month"],
    monthly_df["profit"],
    marker="s",
    linestyle="--",
    label="Profit"
)

plt.plot(
    monthly_df["month"],
    monthly_df["revenue_3_month_avg"],
    linestyle=":",
    linewidth=3,
    label="3-Month Avg Revenue"
)

plt.title("E-Commerce Revenue & Profit Trend")
plt.xlabel("Month")
plt.ylabel("Amount (INR)")
plt.legend()
plt.grid(alpha=0.3)

best_month = monthly_df.loc[monthly_df["revenue"].idxmax()]

plt.annotate(
    f"Best Month: {best_month['month']}",
    xy=(best_month["month"], best_month["revenue"]),
    xytext=(best_month["month"], best_month["revenue"]+10000),
    arrowprops=dict(facecolor="black", arrowstyle="->")
)

plt.tight_layout()
plt.show()

conn.close()
