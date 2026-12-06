
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

RAW_DIR = Path(__file__).resolve().parent / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# 1. Generate customers

regions = {
    "South": ["TX", "FL", "GA", "NC"],
    "West": ["CA", "WA", "AZ", "CO"],
    "Midwest": ["IL", "OH", "MI", "MO"],
    "Northeast": ["NY", "MA", "PA", "NJ"],
}

customers = []

for i in range(1, 301):
    region = random.choice(list(regions))

    customers.append({
        "customer_id": f"C{i:04d}",
        "region": region,
        "state": random.choice(regions[region]),
        "segment": random.choices(
            ["Consumer", "Small Business", "Corporate"],
            [65, 25, 10]
        )[0],
    })

# 2. Generate products

catalog = {
    "Electronics": (25, 350, [
        "Mouse", "Keyboard", "Monitor", "Webcam",
        "Headphones", "Speaker", "USB Hub", "Charger",
        "Router", "SSD"
    ]),
    "Office Supplies": (4, 60, [
        "Notebook", "Pens", "Binder", "Stapler",
        "Folders", "Paper", "Planner", "Markers",
        "Desk Mat", "Scissors"
    ]),
    "Home & Kitchen": (10, 150, [
        "Blender", "Kettle", "Cookware", "Mugs",
        "Toaster", "Lamp", "Storage Bin", "Cutlery",
        "Towels", "Scale"
    ]),
    "Furniture": (40, 500, [
        "Desk", "Chair", "Bookshelf", "Side Table",
        "Cabinet", "Stool", "Bench", "TV Stand",
        "Coffee Table", "Filing Cabinet"
    ]),
    "Sports": (8, 180, [
        "Yoga Mat", "Dumbbells", "Resistance Bands",
        "Water Bottle", "Jump Rope", "Gym Bag",
        "Foam Roller", "Basketball", "Tennis Racket",
        "Exercise Ball"
    ]),
}

products = []

for category, (low, high, names) in catalog.items():
    for name in names:
        price = round(random.uniform(low, high), 2)

        products.append({
            "product_id": f"P{len(products) + 1:03d}",
            "product_name": name,
            "category": category,
            "list_price": price,
            "standard_cost": round(
                price * random.uniform(0.45, 0.85), 2
            ),
        })

# 3. Generate orders

orders = []

for i in range(1, 1651):
    customer = random.choice(customers)
    product = random.choice(products)

    order_date = date(2025, 1, 1) + timedelta(
        days=random.randint(0, 364)
    )

    method = random.choices(
        ["Standard", "Express"], [80, 20]
    )[0]

    promised_days = 5 if method == "Standard" else 2

    shipping_days = max(0, promised_days + random.choices(
        [-2, -1, 0, 1, 2, 3],
        [15, 25, 35, 12, 8, 5]
    )[0])

    orders.append({
        "order_id": f"O{i:05d}",
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "order_date": order_date.strftime(random.choice(
            ["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"]
        )),
        "quantity": random.choices(
            [1, 2, 3, 4, 5], [50, 25, 15, 7, 3]
        )[0],
        "unit_price": product["list_price"],
        "unit_cost": product["standard_cost"],
        "discount": random.choices(
            [0, 0.05, 0.10, 0.20, 0.30],
            [50, 15, 20, 10, 5]
        )[0],
        "shipping_method": method,
        "promised_shipping_days": promised_days,
        "shipping_days": shipping_days,
    })

# 4. Introduce intentional data quality problems

for customer in random.sample(customers, 15):
    customer["segment"] = ""

# Missing discount means no promotion in this source.
no_discount = [o for o in orders if o["discount"] == 0]

for order in random.sample(no_discount, 25):
    order["discount"] = ""

shipping_issues = random.sample(orders, 45)

for order in shipping_issues[:25]:
    order["shipping_days"] = ""

for order in shipping_issues[25:]:
    order["shipping_days"] = -random.randint(1, 5)

# Add exact duplicate records.

for records, count in [
    (orders, 30),
    (customers, 5),
    (products, 2)
]:
    records.extend(
        row.copy() for row in random.sample(records, count)
    )
    random.shuffle(records)

# 5. Write the raw CSV files

for filename, records in [
    ("orders.csv", orders),
    ("customers.csv", customers),
    ("products.csv", products)
]:
    with (RAW_DIR / filename).open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=list(records[0])
        )
        writer.writeheader()
        writer.writerows(records)

    print(f"{filename}: {len(records):,} rows generated")

print("Data generation complete.")
