# RetailIQ — E-Commerce Sales Analytics System

A end-to-end data analytics project built using MySQL and Python,
simulating a real-world e-commerce database with sales analysis,
customer insights, and business reporting.

## Tech Stack
- **Database:** MySQL
- **Language:** Python 3
- **Libraries:** pandas, matplotlib, seaborn, mysql-connector-python, Faker

## Project Structure
retailiq/
├── generate_data.py        # Generates and inserts fake data into MySQL
├── analysis_queries.sql    # 10 business analysis SQL queries
├── visualizations.py       # Python charts from query results
├── requirements.txt        # Python dependencies
└── charts/                 # Generated chart images
## Database Schema
7 normalized tables:
- `categories` — Product categories
- `products` — Product catalog with pricing
- `customers` — Customer profiles (Nepali cities)
- `orders` — Customer orders with status tracking
- `order_items` — Individual items within each order
- `payments` — Payment method and status per order
- `reviews` — Customer ratings and feedback

## Key Analyses Performed

### Business Queries (analysis_queries.sql)
1. Total revenue overview (orders, customers, AOV)
2. Monthly revenue trend
3. Revenue by product category with share percentage
4. Top 10 best selling products
5. Top 10 customers by lifetime value
6. Repeat vs one-time buyer segmentation
7. Month over month revenue growth using LAG()
8. Payment method distribution
9. Product rating and review analysis
10. City wise revenue report with RANK()

## SQL Concepts Used
- Multi-table JOINs
- CTEs (WITH clause)
- Window functions (LAG, RANK, DENSE_RANK, NTILE)
- Aggregations with GROUP BY and HAVING
- CASE WHEN expressions
- DATE_FORMAT for time series analysis
- Subqueries

## Charts Generated
| Chart | Description |
|---|---|
| Monthly Revenue Trend | Line chart showing revenue over time |
| Revenue by Category | Bar chart comparing category performance |
| Top 10 Products | Best selling products by units sold |
| Payment Distribution | Pie chart of payment method usage |
| Top 10 Customers | Highest spending customers |
