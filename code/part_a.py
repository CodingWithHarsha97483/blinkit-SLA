import os
import sys
sys.path.insert(0, ".")
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt
import pandas as pd

CLUSTERS = {"andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane",
            "koramangala": "Koramangala", "kormangala": "Koramangala",
            "whitefield": "Whitefield", "white field": "Whitefield",
            "hsr": "HSR Layout", "hsr layout": "HSR Layout"}

def fix_cluster(text):
    return CLUSTERS[text.strip().lower()]

def fix_category(text):
    return text.strip().lower().replace("and", "&").title()

def get_band(hour):
    if hour <= 10:
        return "Morning"
    if hour <= 14:
        return "Lunch"
    if hour <= 18:
        return "Afternoon"
    return "Evening"

def build_clean():
    raw = load_csv("data/orders_raw.csv")
    r = {}
    r["raw_rows"] = len(raw)

    # 1. Remove exact duplicates
    df = drop_exact_duplicates(raw).copy()
    r["duplicate_rows"] = len(raw) - len(df)
    r["rows_after_dedupe"] = len(df)

    # 2. Count the defects
    bad_time = df["delivery_min"] > 90
    bad_dist = df["distance_km"] > 10
    r["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    r["impossible_delivery"] = int(bad_time.sum())
    r["impossible_distance"] = int(bad_dist.sum())
    r["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    r["distinct_category_spellings_before"] = count_distinct(df["category"])

    # 3. Fix spellings
    df["cluster"] = df["cluster"].map(fix_cluster)
    df["category"] = df["category"].map(fix_category)
    r["distinct_cluster_after"] = count_distinct(df["cluster"])
    r["distinct_category_after"] = count_distinct(df["category"])

    # 4. Replace impossible values with the median of valid values
    med_time = float(df.loc[df["delivery_min"] <= 90, "delivery_min"].median())
    med_dist = float(df.loc[df["distance_km"] <= 10, "distance_km"].median())
    r["median_valid_delivery"] = med_time
    r["median_valid_distance"] = med_dist
    df.loc[bad_time, "delivery_min"] = med_time
    df.loc[bad_dist, "distance_km"] = med_dist

    # 5. Drop blank delivery times
    df = df.dropna().copy()
    r["rows_clean"] = len(df)

    # 6. New columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(lambda ts: int(ts[11:13]))
    df["band"] = df["order_hour"].map(get_band)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    r["distinct_order_dates"] = count_distinct(df["order_date"])
    r["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    r["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    r["on_time_pct"] = float(df["on_time"].mean() * 100)
    r["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    r["mean_delivery_min"] = float(df["delivery_min"].mean())
    r["median_delivery_min"] = float(df["delivery_min"].median())
    r["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    r["evening_peak_orders"] = int(df["evening_peak"].sum())
    return df, r

if __name__ == "__main__":
    df, results = build_clean()
    raw = load_csv("data/orders_raw.csv")
    os.makedirs("outputs", exist_ok=True)

    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of items = {int(raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(raw['store_id'].sum())}\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")