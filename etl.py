
import sqlite3
import pandas as pd

DB_PATH = "restaurant.db"

def get_conn():
    return sqlite3.connect(DB_PATH)

# -------------------------
# LOAD RAW TABLES
# -------------------------
def load_table(table_name):
    conn = get_conn()
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    conn.close()
    return df

def load_all_raw():
    return {
        "restaurants": load_table("PRESTAURANT"),
        "drivers": load_table("PDRIVERS"),
        "customers": load_table("PCUSTOMER"),
        "locations": load_table("PCUSTOMERLOCATION"),
        "orders": load_table("PORDER"),
        "order_items": load_table("PORDITEM"),
        "ratings": load_table("PRATINGS"),
        "menu_items": load_table("PMENUITEMS"),
    }

# -------------------------
# ANALYTICS
# -------------------------

def driver_efficiency():
    data = load_all_raw()
    orders = data["orders"]
    drivers = data["drivers"]
    ratings = data["ratings"]

    # Merge orders with drivers
    merged = orders.merge(drivers, left_on="ORDDRIVERID", right_on="DRVID", how="left")

    # Add ratings
    merged = merged.merge(ratings, left_on="ORDID", right_on="ITEMORDID", how="left")

    # Group by driver
    summary = merged.groupby("DRVID").agg({
        "ORDID": "count",
        "TOTALPRICE": "sum",
        "ITEMRATING": "mean"
    }).reset_index()

    summary.rename(columns={
        "ORDID": "orders_count",
        "TOTALPRICE": "total_revenue",
        "ITEMRATING": "avg_rating"
    }, inplace=True)

    return summary.merge(drivers, on="DRVID")

def delivery_times():
    orders = load_table("PORDER")
    return orders.groupby("ORDTIME").agg({
        "ORDID": "count",
        "TOTALPRICE": "sum"
    }).reset_index().rename(columns={
        "ORDID": "orders_count",
        "TOTALPRICE": "revenue"
    })

def item_popularity():
    items = load_table("PMENUITEMS")
    order_items = load_table("PORDITEM")

    merged = order_items.merge(items, on="ITEMID")

    summary = merged.groupby(["ITEMID", "ITEMNAME"]).agg({
        "ORDID": "count",
        "ITEMPRICE": "sum"
    }).reset_index()

    summary.rename(columns={
        "ORDID": "times_ordered",
        "ITEMPRICE": "total_revenue"
    }, inplace=True)

    return summary
