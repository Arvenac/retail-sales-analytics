import logging
import sqlite3
from pathlib import Path

import pandas as pd

# 1. Configure paths and logging
BASE = Path(__file__).resolve().parent
RAW = BASE / 'data' / 'raw'
CLEAN = BASE / 'data' / 'clean'
CLEAN.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s | %(message)s',
    handlers=[
        logging.FileHandler(BASE / 'etl.log', mode='w', encoding='utf-8'),
        logging.StreamHandler(),
    ],
)


def require(condition, message):
    if not condition:
        logging.error(message)
        raise ValueError(message)


# 2. Extract and remove exact duplicates

def extract(filename, key):
    df = pd.read_csv(RAW / filename)
    logging.info('%s: %d raw rows', filename, len(df))
    logging.info('%s: %d duplicate rows removed', filename, df.duplicated().sum())
    df = df.drop_duplicates().copy()
    for column, count in df.isna().sum().items():
        if count:
            logging.info('%s: %s has %d missing values', filename, column, count)
    require(df[key].notna().all() and df[key].is_unique,
            f'{filename}: missing or conflicting primary keys')
    return df


orders = extract('orders.csv', 'order_id')
customers = extract('customers.csv', 'customer_id')
products = extract('products.csv', 'product_id')

# 3. Clean and standardize
customers['segment'] = customers['segment'].fillna('Unknown')
# In this simulated source, missing discount means no promotion.
orders['discount'] = orders['discount'].fillna(0)
orders['order_date'] = pd.to_datetime(
    orders['order_date'], format='mixed', errors='coerce'
)
require(orders['order_date'].notna().all(), 'Invalid order dates detected')
orders['order_date'] = orders['order_date'].dt.strftime('%Y-%m-%d')

negative = orders['shipping_days'] < 0
logging.info('Negative shipping days: %d', negative.sum())
orders.loc[negative, 'shipping_days'] = pd.NA
orders['shipping_days'] = orders['shipping_days'].astype('Int64')

# 4. Transform: calculate business metrics
orders['revenue'] = (
    orders['quantity'] * orders['unit_price'] * (1 - orders['discount'])
).round(2)
orders['total_cost'] = (orders['quantity'] * orders['unit_cost']).round(2)
orders['profit'] = (orders['revenue'] - orders['total_cost']).round(2)
orders['profit_margin_pct'] = (
    orders['profit'] / orders['revenue'].where(orders['revenue'] != 0) * 100
).round(2)

# 1 = late, 0 = on time, NULL = unknown.
orders['late_shipment'] = (
    orders['shipping_days'] > orders['promised_shipping_days']
).astype('Int64')

# 5. Validate primary/foreign keys and business rules
require(orders['customer_id'].isin(customers['customer_id']).all(),
        'Orders contain unknown customers')
require(orders['product_id'].isin(products['product_id']).all(),
        'Orders contain unknown products')
require((orders['quantity'] > 0).all(), 'Invalid order quantity')
require(orders['discount'].between(0, 1).all(), 'Invalid discount')
require((orders[['unit_price', 'unit_cost']] >= 0).all().all(),
        'Invalid prices or costs')
logging.info('Orders with unknown shipping status: %d',
             orders['late_shipment'].isna().sum())

# 6. Load clean CSVs and SQLite tables
# One row per calendar date for time-based analysis.
dates = pd.DataFrame({'date': pd.date_range('2025-01-01', '2025-12-31').strftime('%Y-%m-%d')})
tables = {
    'dim_customers': customers,
    'dim_products': products,
    'dim_date': dates,
    'fact_orders': orders,
}

with sqlite3.connect(BASE / 'retail.db') as conn:
    for name, df in tables.items():
        df.to_csv(CLEAN / f'{name}.csv', index=False)
        df.to_sql(name, conn, if_exists='replace', index=False)
        logging.info('%s: %d clean rows loaded', name, len(df))
    for table, key in [('dim_customers', 'customer_id'),
                       ('dim_products', 'product_id'),
                       ('dim_date', 'date'), ('fact_orders', 'order_id')]:
        conn.execute(f'CREATE UNIQUE INDEX IF NOT EXISTS ux_{table} ON {table} ({key})')

logging.info('ETL complete. Clean CSVs and retail.db are ready.')