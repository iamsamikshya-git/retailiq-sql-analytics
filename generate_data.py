import mysql.connector
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('en_US')  # English names, Nepali cities

# ─────────────────────────────────────────────
# DB Connection — change password if needed
# ─────────────────────────────────────────────
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # 
    database="retailiq"
)
cursor = conn.cursor()

print("✅ Connected to MySQL successfully!\n")

# ─────────────────────────────────────────────
# STEP 1: Clear existing data (clean slate)
# ─────────────────────────────────────────────
print("🧹 Clearing existing data...")
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
for table in ['reviews', 'payments', 'order_items', 'orders', 'customers', 'products', 'categories']:
    cursor.execute(f"TRUNCATE TABLE {table}")
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
conn.commit()
print("✅ Tables cleared.\n")

# ─────────────────────────────────────────────
# STEP 2: Insert Categories
# ─────────────────────────────────────────────
print("📦 Inserting categories...")
categories = [
    ('Electronics',   'Gadgets and electronic devices'),
    ('Clothing',      'Apparel and fashion items'),
    ('Books',         'Fiction, non-fiction and educational'),
    ('Home & Kitchen','Furniture and kitchen essentials'),
    ('Sports',        'Fitness and outdoor equipment'),
    ('Beauty',        'Skincare and personal care'),
    ('Toys',          'Kids toys and games'),
]
cursor.executemany(
    "INSERT INTO categories (category_name, description) VALUES (%s, %s)",
    categories
)
conn.commit()
print(f"✅ {len(categories)} categories inserted.\n")

# ─────────────────────────────────────────────
# STEP 3: Insert 41 Products
# ─────────────────────────────────────────────
print("🛍️  Inserting products...")
products = [
    # Electronics (category_id = 1)
    ('Wireless Earbuds Pro',       1, 2499.00, 150),
    ('Smartphone 5G Ultra',        1, 18999.00, 80),
    ('Laptop Stand Adjustable',    1, 1299.00, 120),
    ('USB-C Hub 7-in-1',           1, 1799.00,  90),
    ('Mechanical Keyboard',        1, 3499.00,  60),
    ('27-inch Monitor',            1, 14999.00, 40),
    ('Webcam HD 1080p',            1, 2199.00,  75),
    ('Portable Charger 20000mAh',  1, 1499.00, 200),
    # Clothing (category_id = 2)
    ("Men's Cotton T-Shirt",       2,  399.00, 500),
    ("Women's Kurta Printed",      2,  699.00, 400),
    ("Men's Formal Shirt",         2,  899.00, 300),
    ("Women's Jeans Slim Fit",     2, 1299.00, 250),
    ("Men's Sports Shorts",        2,  499.00, 350),
    ('Winter Jacket Unisex',       2, 2499.00, 100),
    # Books (category_id = 3)
    ('Python Programming Book',    3,  599.00, 300),
    ('Data Structures & Algo',     3,  799.00, 200),
    ('SQL for Data Analysis',      3,  649.00, 250),
    ('Clean Code',                 3,  549.00, 180),
    ('The Alchemist',              3,  299.00, 400),
    ('Atomic Habits',              3,  399.00, 350),
    # Home & Kitchen (category_id = 4)
    ('Coffee Maker Drip',          4, 3499.00,  60),
    ('Air Fryer 4L',               4, 4999.00,  45),
    ('Non-Stick Cookware Set',     4, 2199.00,  80),
    ('Water Purifier RO',          4, 8999.00,  30),
    ('Dinner Set 24 Pieces',       4, 1999.00,  70),
    ('Microwave Oven 20L',         4, 6999.00,  35),
    # Sports (category_id = 5)
    ('Yoga Mat Anti-Slip',         5,  799.00, 250),
    ('Dumbbells Set 10kg',         5, 1299.00, 100),
    ("Men's Running Shoes",        5, 1899.00, 200),
    ('Resistance Bands Set',       5,  499.00, 300),
    ('Cycling Helmet',             5, 1199.00,  80),
    ('Badminton Racket Set',       5,  899.00, 120),
    # Beauty (category_id = 6)
    ('Sunscreen SPF 50',           6,  349.00, 400),
    ('Face Wash Neem',             6,  199.00, 500),
    ('Hair Dryer 1800W',           6, 1599.00,  90),
    ('Moisturizer Vitamin C',      6,  449.00, 350),
    ('Lipstick Matte Set',         6,  599.00, 200),
    # Toys (category_id = 7)
    ('LEGO Classic Set',           7, 2999.00,  80),
    ('Remote Control Car',         7, 1499.00, 100),
    ('Board Game Family',          7,  899.00, 120),
    ('Puzzle 1000 Pieces',         7,  499.00, 150),
    ('Soft Teddy Bear',            7,  699.00, 200),
]
cursor.executemany(
    "INSERT INTO products (product_name, category_id, price, stock_quantity) VALUES (%s, %s, %s, %s)",
    products
)
conn.commit()
print(f"✅ {len(products)} products inserted.\n")

# ─────────────────────────────────────────────
# STEP 4: Insert 100 Nepali Customers
# ─────────────────────────────────────────────
print("👥 Inserting 100 Nepali customers...")

nepali_cities = [
    ('Kathmandu',  'Bagmati'),
    ('Pokhara',    'Gandaki'),
    ('Lalitpur',   'Bagmati'),
    ('Bhaktapur',  'Bagmati'),
    ('Biratnagar', 'Koshi'),
    ('Birgunj',    'Madhesh'),
    ('Dharan',     'Koshi'),
    ('Butwal',     'Lumbini'),
    ('Hetauda',    'Bagmati'),
    ('Janakpur',   'Madhesh'),
    ('Nepalgunj',  'Lumbini'),
    ('Dhangadhi',  'Sudurpashchim'),
    ('Itahari',    'Koshi'),
    ('Bharatpur',  'Bagmati'),
    ('Damak',      'Koshi'),
]

# Realistic Nepali first and last names
nepali_first_names = [
    'Aarav', 'Aayush', 'Abhishek', 'Alisha', 'Amrit', 'Anita', 'Anjali',
    'Anup', 'Arpana', 'Ashim', 'Ashmita', 'Asmita', 'Bibek', 'Bikash',
    'Binita', 'Binod', 'Bipana', 'Bishnu', 'Deepak', 'Dipika', 'Ganesh',
    'Gita', 'Hari', 'Kamal', 'Kiran', 'Krishna', 'Laxmi', 'Manish',
    'Maya', 'Milan', 'Nabin', 'Nisha', 'Nitesh', 'Prabesh', 'Prajwal',
    'Prashant', 'Pratik', 'Priya', 'Rabina', 'Rachana', 'Rahul', 'Rajesh',
    'Rajan', 'Ramesh', 'Ranjit', 'Rashmi', 'Ravi', 'Ritesh', 'Roshan',
    'Sabina', 'Sagun', 'Sameer', 'Sandesh', 'Sangita', 'Sanjay', 'Sanjiv',
    'Santosh', 'Sarita', 'Saroj', 'Shreya', 'Shyam', 'Sita',
    'Srijana', 'Subash', 'Sujan', 'Suman', 'Sunita', 'Suresh', 'Sushmita',
    'Swostika', 'Ujjwal', 'Umesh', 'Usha', 'Bibha', 'Yukta', 'Yubraj',
]

nepali_last_names = [
    'Adhikari', 'Aryal', 'Bajracharya', 'Basnet', 'Bhandari', 'Bhattarai',
    'Bogati', 'Chaudhary', 'Dahal', 'Devkota', 'Dhakal', 'Gautam',
    'Gharti', 'Ghimire', 'Gurung', 'Gyawali', 'Joshi', 'Kafle',
    'Karki', 'Katwal', 'KC', 'Khadka', 'Koirala', 'Lamichhane',
    'Lama', 'Limbu', 'Luitel', 'Magar', 'Maharjan', 'Mainali',
    'Niroula', 'Oli', 'Pandey', 'Parajuli', 'Pathak', 'Paudel',
    'Pokhrel', 'Pradhan', 'Prajapati', 'Prasai', 'Rai', 'Rajbhandari',
    'Regmi', 'Rijal', 'Sapkota', 'Shah', 'Sharma', 'Shrestha',
    'Subedi', 'Tamang', 'Thapa', 'Tiwari', 'Upreti', 'Yadav',
]

customers = []
emails_used = set()
start_date = datetime(2022, 1, 1)
end_date   = datetime(2023, 12, 31)

for _ in range(100):
    first = random.choice(nepali_first_names)
    last  = random.choice(nepali_last_names)
    domain = random.choice(['gmail.com', 'yahoo.com', 'outlook.com'])
    email  = f"{first.lower()}.{last.lower()}{random.randint(1, 999)}@{domain}"
    while email in emails_used:
        email = f"{first.lower()}.{last.lower()}{random.randint(1, 9999)}@gmail.com"
    emails_used.add(email)

    # Nepali phone numbers start with 98 or 97
    phone = random.choice(['98', '97']) + ''.join([str(random.randint(0, 9)) for _ in range(8)])
    city, province = random.choice(nepali_cities)
    reg_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))

    customers.append((first, last, email, phone, city, province, reg_date.strftime('%Y-%m-%d')))

cursor.executemany(
    "INSERT INTO customers (first_name, last_name, email, phone, city, state, registration_date) VALUES (%s,%s,%s,%s,%s,%s,%s)",
    customers
)
conn.commit()
print(f"✅ 100 Nepali customers inserted.\n")

# ─────────────────────────────────────────────
# STEP 5: Insert ~500 Orders + Order Items
# ─────────────────────────────────────────────
print("🛒 Inserting orders and order items...")

cursor.execute("SELECT product_id, price FROM products")
product_data = {row[0]: float(row[1]) for row in cursor.fetchall()}
product_ids  = list(product_data.keys())

order_start = datetime(2023, 1, 1)
order_end   = datetime(2024, 12, 31)

# delivered weighted 3x for realistic distribution
statuses = ['delivered', 'delivered', 'delivered', 'shipped', 'cancelled', 'pending']

total_orders = 0
total_items  = 0

for customer_id in range(1, 101):
    num_orders = random.randint(3, 8)
    for _ in range(num_orders):
        order_date = order_start + timedelta(
            days=random.randint(0, (order_end - order_start).days)
        )
        status   = random.choice(statuses)
        city_name = random.choice(nepali_cities)[0]
        shipping  = f"{city_name}, Nepal"

        chosen_products = random.sample(product_ids, random.randint(1, 4))
        quantities      = [random.randint(1, 3) for _ in chosen_products]
        total_amount    = sum(product_data[p] * q for p, q in zip(chosen_products, quantities))

        cursor.execute(
            "INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES (%s,%s,%s,%s,%s)",
            (customer_id, order_date, status, round(total_amount, 2), shipping)
        )
        order_id = cursor.lastrowid
        total_orders += 1

        for pid, qty in zip(chosen_products, quantities):
            cursor.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (%s,%s,%s,%s)",
                (order_id, pid, qty, product_data[pid])
            )
            total_items += 1

conn.commit()
print(f"✅ {total_orders} orders and {total_items} order items inserted.\n")

# ─────────────────────────────────────────────
# STEP 6: Insert Payments for Every Order
# ─────────────────────────────────────────────
print("💳 Inserting payments...")

cursor.execute("SELECT order_id, total_amount, order_date, status FROM orders")
all_orders = cursor.fetchall()

payment_methods = ['credit_card', 'debit_card', 'upi', 'net_banking', 'cod']
payments = []

for order_id, total, order_date, status in all_orders:
    method = random.choice(payment_methods)
    if status == 'cancelled':
        pay_status = random.choice(['failed', 'refunded'])
    elif status == 'pending':
        pay_status = 'pending'
    else:
        pay_status = 'completed'
    pay_date = order_date + timedelta(minutes=random.randint(2, 30))
    payments.append((order_id, pay_date, method, pay_status, float(total)))

cursor.executemany(
    "INSERT INTO payments (order_id, payment_date, payment_method, payment_status, amount) VALUES (%s,%s,%s,%s,%s)",
    payments
)
conn.commit()
print(f"✅ {len(payments)} payments inserted.\n")

# ─────────────────────────────────────────────
# STEP 7: Insert ~300 Reviews
# ─────────────────────────────────────────────
print("⭐ Inserting reviews...")

review_texts = {
    5: ["Absolutely love it!", "Best purchase ever!", "Exceeded my expectations.",
        "Highly recommend!", "Perfect product. Very satisfied."],
    4: ["Very good quality.", "Happy with the purchase.", "Works as described.",
        "Good value for money.", "Satisfied with this product."],
    3: ["Decent product.", "Average quality, could be better.",
        "It is okay, not great.", "Meets basic needs.", "Nothing special."],
    2: ["Below expectations.", "Not worth the price.",
        "Quality issues noticed.", "Disappointed with this.", "Would not recommend."],
    1: ["Very poor quality.", "Complete waste of money.",
        "Stopped working very soon.", "Terrible experience.", "Avoid this product."],
}

reviews      = []
review_pairs = set()

cursor.execute("SELECT order_id, customer_id FROM orders WHERE status = 'delivered'")
delivered = cursor.fetchall()

for order_id, customer_id in random.sample(delivered, min(300, len(delivered))):
    cursor.execute("SELECT product_id FROM order_items WHERE order_id = %s", (order_id,))
    prods = [r[0] for r in cursor.fetchall()]
    for pid in prods:
        if (customer_id, pid) not in review_pairs and len(reviews) < 300:
            rating   = random.choices([5, 4, 3, 2, 1], weights=[40, 30, 15, 10, 5])[0]
            text     = random.choice(review_texts[rating])
            rev_date = datetime(2023, 1, 1) + timedelta(days=random.randint(30, 700))
            reviews.append((customer_id, pid, rating, text, rev_date))
            review_pairs.add((customer_id, pid))

cursor.executemany(
    "INSERT INTO reviews (customer_id, product_id, rating, review_text, review_date) VALUES (%s,%s,%s,%s,%s)",
    reviews
)
conn.commit()
print(f"✅ {len(reviews)} reviews inserted.\n")

# ─────────────────────────────────────────────
# FINAL SUMMARY
# ─────────────────────────────────────────────
print("=" * 45)
print("🎉  DATABASE POPULATED SUCCESSFULLY!")
print("=" * 45)
for table in ['categories', 'products', 'customers', 'orders', 'order_items', 'payments', 'reviews']:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"  {table:<15} →  {count} rows")
print("=" * 45)

cursor.close()
conn.close()