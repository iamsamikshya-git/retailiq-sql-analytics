import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ─────────────────────────────────────────────
# DB Connection
# ─────────────────────────────────────────────
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="retailiq"
)

print(" Connected to MySQL\n")

# create a folder to save charts
os.makedirs("charts", exist_ok=True)

# style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["font.size"] = 12

# ─────────────────────────────────────────────
# CHART 1 — Monthly Revenue Trend (Line Chart)
# ─────────────────────────────────────────────
print(" Generating Chart 1: Monthly Revenue Trend...")

query1 = """
    SELECT 
        DATE_FORMAT(o.order_date, '%Y-%m') AS month,
        ROUND(SUM(p.amount), 2)            AS monthly_revenue
    FROM orders o
    JOIN payments p ON o.order_id = p.order_id
    WHERE p.payment_status = 'completed'
    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
    ORDER BY month
"""
df1 = pd.read_sql(query1, conn)

fig, ax = plt.subplots()
ax.plot(df1['month'], df1['monthly_revenue'], marker='o', color='#2563EB', linewidth=2.5)
ax.fill_between(df1['month'], df1['monthly_revenue'], alpha=0.1, color='#2563EB')
ax.set_title('Monthly Revenue Trend', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Month')
ax.set_ylabel('Revenue (NPR)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('charts/01_monthly_revenue_trend.png', dpi=150)
plt.close()
print(" Chart 1 saved.\n")

# ─────────────────────────────────────────────
# CHART 2 — Revenue by Category (Bar Chart)
# ─────────────────────────────────────────────
print(" Generating Chart 2: Revenue by Category...")

query2 = """
    SELECT 
        c.category_name,
        ROUND(SUM(oi.subtotal), 2) AS total_revenue
    FROM order_items oi
    JOIN products p   ON oi.product_id  = p.product_id
    JOIN categories c ON p.category_id  = c.category_id
    JOIN orders o     ON oi.order_id    = o.order_id
    WHERE o.status != 'cancelled'
    GROUP BY c.category_name
    ORDER BY total_revenue DESC
"""
df2 = pd.read_sql(query2, conn)

fig, ax = plt.subplots()
colors = ['#2563EB','#3B82F6','#60A5FA','#93C5FD','#BFDBFE','#DBEAFE','#EFF6FF']
bars = ax.bar(df2['category_name'], df2['total_revenue'], color=colors)
ax.set_title('Total Revenue by Product Category', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Category')
ax.set_ylabel('Revenue (NPR)')

# add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    ax.annotate(f'NPR {height:,.0f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 5), textcoords="offset points",
                ha='center', fontsize=9)

plt.xticks(rotation=20, ha='right')
plt.tight_layout()
plt.savefig('charts/02_revenue_by_category.png', dpi=150)
plt.close()
print(" Chart 2 saved.\n")

# ─────────────────────────────────────────────
# CHART 3 — Top 10 Products by Units Sold (Horizontal Bar)
# ─────────────────────────────────────────────
print(" Generating Chart 3: Top 10 Products...")

query3 = """
    SELECT 
        p.product_name,
        SUM(oi.quantity)           AS units_sold,
        ROUND(SUM(oi.subtotal), 2) AS total_revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    JOIN orders o   ON oi.order_id   = o.order_id
    WHERE o.status != 'cancelled'
    GROUP BY p.product_id, p.product_name
    ORDER BY units_sold DESC
    LIMIT 10
"""
df3 = pd.read_sql(query3, conn)
df3 = df3.sort_values('units_sold')  # ascending for horizontal bar

fig, ax = plt.subplots()
bars = ax.barh(df3['product_name'], df3['units_sold'], color='#2563EB')
ax.set_title('Top 10 Products by Units Sold', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Units Sold')
ax.set_ylabel('Product')

for bar in bars:
    width = bar.get_width()
    ax.annotate(f'{int(width)}',
                xy=(width, bar.get_y() + bar.get_height() / 2),
                xytext=(5, 0), textcoords="offset points",
                va='center', fontsize=10)

plt.tight_layout()
plt.savefig('charts/03_top10_products.png', dpi=150)
plt.close()
print(" Chart 3 saved.\n")

# ─────────────────────────────────────────────
# CHART 4 — Payment Method Distribution (Pie Chart)
# ─────────────────────────────────────────────
print(" Generating Chart 4: Payment Method Distribution...")

query4 = """
    SELECT 
        payment_method,
        COUNT(*) AS total
    FROM payments
    WHERE payment_status = 'completed'
    GROUP BY payment_method
    ORDER BY total DESC
"""
df4 = pd.read_sql(query4, conn)

fig, ax = plt.subplots(figsize=(8, 8))
colors_pie = ['#2563EB','#3B82F6','#60A5FA','#93C5FD','#BFDBFE']
wedges, texts, autotexts = ax.pie(
    df4['total'],
    labels=df4['payment_method'],
    autopct='%1.1f%%',
    colors=colors_pie,
    startangle=140,
    pctdistance=0.82
)
for text in autotexts:
    text.set_fontsize(11)
ax.set_title('Payment Method Distribution', fontsize=16, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('charts/04_payment_distribution.png', dpi=150)
plt.close()
print(" Chart 4 saved.\n")

# ─────────────────────────────────────────────
# CHART 5 — Top 10 Customers by Spending (Horizontal Bar)
# ─────────────────────────────────────────────
print("📊 Generating Chart 5: Top 10 Customers...")

query5 = """
    SELECT 
        CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
        ROUND(SUM(p.amount), 2)                AS total_spent
    FROM customers c
    JOIN orders o   ON c.customer_id = o.customer_id
    JOIN payments p ON o.order_id    = p.order_id
    WHERE p.payment_status = 'completed'
    GROUP BY c.customer_id, c.first_name, c.last_name
    ORDER BY total_spent DESC
    LIMIT 10
"""
df5 = pd.read_sql(query5, conn)
df5 = df5.sort_values('total_spent')

fig, ax = plt.subplots()
bars = ax.barh(df5['customer_name'], df5['total_spent'], color='#2563EB')
ax.set_title('Top 10 Customers by Total Spending', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Total Spent (NPR)')
ax.set_ylabel('Customer')

for bar in bars:
    width = bar.get_width()
    ax.annotate(f'NPR {width:,.0f}',
                xy=(width, bar.get_y() + bar.get_height() / 2),
                xytext=(5, 0), textcoords="offset points",
                va='center', fontsize=9)

plt.tight_layout()
plt.savefig('charts/05_top10_customers.png', dpi=150)
plt.close()
print(" Chart 5 saved.\n")

# ─────────────────────────────────────────────
# DONE
# ─────────────────────────────────────────────
conn.close()

print("=" * 45)
print("  ALL 5 CHARTS GENERATED SUCCESSFULLY!")
print("=" * 45)
print(" Charts saved in: retailiq/charts/")
print("   01_monthly_revenue_trend.png")
print("   02_revenue_by_category.png")
print("   03_top10_products.png")
print("   04_payment_distribution.png")
print("   05_top10_customers.png")