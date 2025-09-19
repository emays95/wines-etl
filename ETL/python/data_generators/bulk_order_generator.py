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
NUM_CARTS = 75000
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


def generate_wineries():
    unique_wineries = DF['winery'].unique()
    wineries_df = DF[DF['winery'].isin(unique_wineries)][['wineryID', 'winery', 'country']]
    return wineries_df.to_csv('wineries.csv')


def generate_wines():
    wines = DF[['wineID', 'title', 'designation', 'vintage',
                'variety', 'wineryID', 'country', 'province',
                'region_1', 'region_2', 'price']]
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


def generate_cart(n):
    print('generating carts...')
    carts_list = pd.DataFrame({
        "cart_id": [str(i).zfill(7) for i in range(n)],
        "date": [(START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))).strftime("%Y-%m-%d") for _ in range(n)]
        })
    carts = pd.DataFrame(carts_list)
    carts.to_csv('carts.csv')


def generate_transactions(batch_size, total_transactions, wines_df, carts_df, customers_df):

    for i in range(0, total_transactions, batch_size):
        print(f"Generating batch {i // batch_size + 1} of {total_transactions//batch_size}")
        lines = []
        for j in range(batch_size):
            line = generate_line_item(wines_df, carts_df, customers_df)
            lines.append(line)

        transactions = pd.DataFrame(lines, columns=["cart_id",
                                                    "product_id",
                                                    "cust_id",
                                                    "quantity",
                                                    "total"])
        transactions.to_csv(f"transactions_part_{i // batch_size + 1:02}.csv", index=False)


def generate_line_item(wines_df, cart_df, customers_df):
    wine = wines_df.sample(1).iloc[0]
    quantity = np.random.choice(range(1, 25))
    li = [np.random.choice(cart_df.cart_id),  # "cart_id"
          wine.wineID,    # "product_id"
          np.random.choice(customers_df.customer_id),
          quantity,   # "quantity"
          round(wine.price * quantity, 2)  # "total"
          ]
    return li


def generate_inventory_orders(warehouses_df, num_orders):

    orders = pd.DataFrame({
        "order_id": [str(i).zfill(7) for i in range(num_orders)],
        "date": [(START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))).strftime("%Y-%m-%d") for _ in range(num_orders)]
        })
    orders.to_csv('orders.csv')


def generate_inventory_purchase(wines_df, num_orders, orders_df):
    purchase_lines = []
    for i in range(0, num_orders):

        p_lines = generate_inventory_purchase_line(wines_df, orders_df)
        purchase_lines.append(p_lines)

    transactions = pd.DataFrame(purchase_lines, columns=["order_id",
                                                "wineID",
                                                "quantity",
                                                "total"])
    transactions.to_csv(f"inventory_purchases.csv", index=False)


def generate_inventory_purchase_line(wines_df, orders_df):
    order_id = np.random.choice(orders_df.order_id)
    wine = wines_df.sample(1).iloc[0]
    quantity = np.random.choice(range(12, 145, 12))
    wholesale_discount = np.random.random_integers(75, 90)
    purchase = [order_id,  # "order_id"
                wine.wineID,    # "product_id"
                quantity,  # "quantity"
                round(wine.price * quantity * (wholesale_discount/100), 2)]  # "total"
    return purchase


# regions = generate_regions(NUM_REGIONS)
# generate_wineries()
# wineries = pd.read_csv('wineries.csv')
# generate_wines()
# generate_customers(NUM_CUSTOMERS)
customers = pd.read_csv('customers.csv')
# generate_cart(NUM_CARTS)
# generate_inventory_orders(WAREHOUSES, NUM_INV_ORDERS)


wines = pd.read_csv('wines.csv')
# orders = pd.read_csv('orders.csv')

carts = pd.read_csv('carts.csv')
#
# WAREHOUSES.to_csv('warehouses.csv')
# generate_inventory_purchase(wines, NUM_INV_ORDERS, orders)
# #
# #
generate_transactions(batch_size=TRANSACTION_BATCH_SIZE,
                      total_transactions=NUM_TRANSACTIONS,
                      wines_df=wines,
                      carts_df=carts,
                      customers_df=customers)



