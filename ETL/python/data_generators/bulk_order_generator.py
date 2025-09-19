import pandas as pd
import numpy as np
import random
import os
from faker import Faker
from datetime import datetime, timedelta
from uuid import uuid4

fake = Faker()
Faker.seed(42)
np.random.seed(42)
random.seed(42)

# Configurable Parameters
NUM_CUSTOMERS = 15000
NUM_WINERIES = 100
NUM_WINES = 800
NUM_REGIONS = 50
NUM_TRANSACTIONS = 100000
TRANSACTION_BATCH_SIZE = 100000
NUM_INV_ORDERS = 10000
START_DATE = datetime(2016, 1, 1)
END_DATE = datetime(2024, 12, 31)

DF = pd.read_csv('winemag130post.csv')
REGIONS = pd.read_csv('../../../regions.csv', index_col=0)
VARIETALS = REGIONS.varietal.unique()

PREMIUM_REGIONS = ["Napa Valley", "Bordeaux", "Barolo", "Tuscany", "Willamette Valley"]
WAREHOUSES = pd.DataFrame(data={("6401", "US Pacific", 95350),
                                ("1053", "US East", 27601),
                                ("5505", "US Midwest", 60606),
                                ("2222", "US South", 37211)},
                          columns=["warehouse_id", "warehouse_name", "zipcode"])

# def generate_regions(n):
#     return pd.DataFrame({
#         "region_id": [f"R{i+1:03}" for i in range(n)],
#         "region_name": [fake.city() for _ in range(n)],
#         "country": ["United States"] * n,
#         "appellation": [fake.state() for _ in range(n)]
#     })


def generate_wineries(n):
    regions = REGIONS["region"].tolist()
    return pd.DataFrame({
        "winery_id": [f"W{i+1:03}" for i in range(n)],
        "winery_name": [fake.company() + " Winery" for _ in range(n)],
        "region": random.choices(regions, k=n)
    }).to_csv('wineries.csv')


def generate_wines(wineries_df, n):
    wines = []
    for i in range(n):
        winery = wineries_df.sample(1).iloc[0]
        varietal = random.choice(VARIETALS)
        blend = (
            random.sample(sorted(VARIETALS), k=random.randint(2, 3))
            if random.random() < 0.2 else [varietal]
        )
        vintage = random.randint(1970, 2023)

        price = (
            round(random.uniform(50, 200), 2) if winery.region in PREMIUM_REGIONS else
            round(random.uniform(10, 60), 2)
        )
        wines.append({
            "product_id": f"P{i+1:05}",
            "title": f"{winery.winery_name} {vintage} {'/'.join(blend)}",
            "category": winery.winery_name,
            "country": "United States",
            "region": winery.region,
            "varietal": ", ".join(blend),
            "vintage": vintage,
            "price": price,
            "winery_id": winery.winery_id
        })
    return pd.DataFrame(wines).to_csv('wines.csv')


def generate_customers(n):
    age_distribution = np.random.normal(loc=45, scale=15, size=n).astype(int)
    income_distribution = np.random.lognormal(mean=10.5, sigma=0.5, size=n).astype(int)
    # segments = ["Enthusiast", "Collector", "Casual", "Gift Buyer", "Explorer"]
    return pd.DataFrame({
        "customer_id": [f"C{i+1:06}" for i in range(n)],
        "age": np.clip(age_distribution, 21, 90),
        "zipcode": [fake.zipcode() for _ in range(n)],
        "income": income_distribution}).to_csv('customers.csv')


def generate_cart(n, customers_df):
    print('generating carts...')
    carts_list = pd.DataFrame({
        "cart_id": [str(i).zfill(7) for i in range(n)],
        "customer_id": [np.random.choice(customers_df.customer_id) for _ in range(n)],
        "date": [(START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))).strftime("%Y-%m-%d") for _ in range(n)]
        })
    carts = pd.DataFrame(carts_list)
    carts.to_csv('carts.csv')


def generate_transactions(batch_size, total_transactions, wines_df, carts_df):

    for i in range(0, total_transactions, batch_size):
        print(f"Generating batch {i // batch_size + 1} of {total_transactions//batch_size}")
        lines = []
        for j in range(batch_size):
            line = generate_line_item(wines_df, carts_df)
            lines.append(line)

        transactions = pd.DataFrame(lines, columns=["cart_id",
                                                    "product_id",
                                                    "quantity",
                                                    "total"])
        transactions.to_csv(f"transactions_part_{i // batch_size + 1:02}.csv", index=False)


def generate_line_item(wines_df, cart_df):
    wine = wines_df.sample(1).iloc[0]
    quantity = np.random.choice(range(1, 25))
    li = [np.random.choice(cart_df.cart_id),  # "cart_id"
          wine.product_id,    # "product_id"
          quantity,   # "quantity"
          round(wine.price * quantity, 2)  # "total"
          ]
    return li


def generate_inventory_orders(warehouses_df, num_orders):

    orders = pd.DataFrame({
        "order_id": [str(i).zfill(7) for i in range(num_orders)],
        "warehouse_id": [np.random.choice(warehouses_df.warehouse_id) for _ in range(num_orders)],
        "date": [(START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))).strftime("%Y-%m-%d") for _ in range(num_orders)]
        })
    orders.to_csv('orders.csv')


def generate_inventory_purchase(wines_df, num_orders, orders_df):
    purchase_lines = []
    for i in range(0, num_orders):

        p_lines = generate_inventory_purchase_line(wines_df, orders_df)
        purchase_lines.append(p_lines)

    transactions = pd.DataFrame(purchase_lines, columns=["order_id",
                                                "product_id",
                                                "quantity",
                                                "total"])
    transactions.to_csv(f"inventory_purchases.csv", index=False)


def generate_inventory_purchase_line(wines_df, orders_df):
    order_id = np.random.choice(orders_df.order_id)
    wine = wines_df.sample(1).iloc[0]
    quantity = np.random.choice(range(12, 145, 12))
    wholesale_discount = np.random.random_integers(75, 90)
    purchase = [order_id,  # "order_id"
                wine.product_id,    # "product_id"
                quantity,  # "quantity"
                round(wine.price * quantity * (wholesale_discount/100), 2)]  # "total"
    return purchase

# regions = generate_regions(NUM_REGIONS)
# generate_wineries(NUM_WINERIES)
# wineries = pd.read_csv('wineries.csv')
# generate_wines(wineries, NUM_WINES)
# generate_customers(NUM_CUSTOMERS)
# generate_cart(NUM_CARTS, customers)
# generate_inventory_orders(WAREHOUSES, NUM_INV_ORDERS)


wines = pd.read_csv('wines.csv')
orders = pd.read_csv('orders.csv')
# customers = pd.read_csv('customers.csv')
# carts = pd.read_csv('carts.csv')

WAREHOUSES.to_csv('warehouses.csv')
# generate_inventory_purchase(wines, NUM_INV_ORDERS, orders)
# #
# #
# generate_transactions(batch_size=TRANSACTION_BATCH_SIZE,
#                       total_transactions=NUM_TRANSACTIONS,
#                       wines_df=wines,
#                       carts_df=carts)



