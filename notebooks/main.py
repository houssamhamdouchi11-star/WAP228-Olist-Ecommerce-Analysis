import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("../data/olist.db")

# Load CSV files
orders = pd.read_csv("../data/olist_orders_dataset.csv")
items = pd.read_csv("../data/olist_order_items_dataset.csv")
products = pd.read_csv("../data/olist_products_dataset.csv")
customers = pd.read_csv("../data/olist_customers_dataset.csv")
payments = pd.read_csv("../data/olist_order_payments_dataset.csv")
sellers = pd.read_csv("../data/olist_sellers_dataset.csv")
reviews = pd.read_csv("../data/olist_order_reviews_dataset.csv")
translation = pd.read_csv("../data/product_category_name_translation.csv")

# Save to SQLite
orders.to_sql("orders", conn, if_exists="replace", index=False)
items.to_sql("order_items", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)
customers.to_sql("customers", conn, if_exists="replace", index=False)
payments.to_sql("payments", conn, if_exists="replace", index=False)
sellers.to_sql("sellers", conn, if_exists="replace", index=False)
reviews.to_sql("reviews", conn, if_exists="replace", index=False)
translation.to_sql("translation", conn, if_exists="replace", index=False)

print("Database created successfully.")

# Monthly revenue
monthly_revenue = pd.read_sql_query("""
SELECT substr(o.order_purchase_timestamp, 1, 7) AS month,
       SUM(p.payment_value) AS revenue
FROM orders o
JOIN payments p ON o.order_id = p.order_id
GROUP BY month
ORDER BY month;
""", conn)

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"])
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../images/monthly_revenue.png")
plt.show()

# Payment type distribution
payment_types = pd.read_sql_query("""
SELECT payment_type,
       COUNT(*) AS total_payments
FROM payments
GROUP BY payment_type
ORDER BY total_payments DESC;
""", conn)

plt.figure(figsize=(8, 5))
plt.bar(payment_types["payment_type"], payment_types["total_payments"])
plt.title("Payment Type Distribution")
plt.xlabel("Payment Type")
plt.ylabel("Number of Payments")
plt.tight_layout()
plt.savefig("../images/payment_types.png")
plt.show()

# Top 10 customer states
top_states = pd.read_sql_query("""
SELECT c.customer_state,
       COUNT(*) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_state
ORDER BY total_orders DESC
LIMIT 10;
""", conn)

plt.figure(figsize=(8, 5))
plt.bar(top_states["customer_state"], top_states["total_orders"])
plt.title("Top 10 Customer States by Orders")
plt.xlabel("State")
plt.ylabel("Total Orders")
plt.tight_layout()
plt.savefig("../images/top_states.png")
plt.show()

print("Charts created successfully.")