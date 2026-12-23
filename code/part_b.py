import os
import sys
sys.path.insert(0, ".")
from helpers import welch_test, fmt
from part_a import build_clean
import pandas as pd

def make_table(df, key):
    g = df.groupby(key)
    table = pd.DataFrame({"orders": g["on_time"].count(),
                          "on_time_pct": g["on_time"].mean() * 100,
                          "mean_delivery_min": g["delivery_min"].mean()})
    return table.sort_values(by="on_time_pct", ascending=True)

def save(table, name, key):
    table.to_csv(f"outputs/{name}.csv", index_label=key, float_format="%.4f")

if __name__ == "__main__":
    df, _ = build_clean()
    df["cell"] = df["cluster"] + " | " + df["band"]
    os.makedirs("outputs", exist_ok=True)

    # B.1: on-time tables, worst first
    cells = make_table(df, "cell")
    cells = cells[cells["orders"] >= 150]
    bands = make_table(df, "band")
    categories = make_table(df, "category")
    clusters = make_table(df, "cluster")
    save(cells, "part_b_cell_table", "cell")
    save(bands, "part_b_band_table", "band")
    save(categories, "part_b_category_table", "category")
    save(clusters, "part_b_cluster_table", "cluster")

    r = {"cells_with_150_or_more": len(cells)}
    for i in range(3):
        r[f"bottleneck_{i+1}"] = cells.index[i]
        r[f"bottleneck_{i+1}_on_time_pct"] = cells["on_time_pct"].iloc[i]
    r["fourth_lowest_cell"] = cells.index[3]
    r["fourth_lowest_on_time_pct"] = cells["on_time_pct"].iloc[3]
    for name, table in [("band", bands), ("category", categories), ("cluster", clusters)]:
        r[f"lowest_{name}"] = table.index[0]
        r[f"lowest_{name}_on_time_pct"] = table["on_time_pct"].iloc[0]

    # B.2: are the differences real?
    in_bottleneck = df["cell"].isin(list(cells.index[:3]))
    r["bottleneck_orders"] = int(in_bottleneck.sum())

    tests = {
        "test1": (df[~in_bottleneck]["delivery_min"], df[in_bottleneck]["delivery_min"]),
        "test2": (df[df["cluster"] == "Thane"]["delivery_min"],
                  df[df["cluster"] == "Powai"]["delivery_min"]),
    }
    for name, (a, b) in tests.items():
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        r[f"{name}_mean_a"] = mean_a
        r[f"{name}_mean_b"] = mean_b
        r[f"{name}_t"] = t
        r[f"{name}_df"] = dof
        r[f"{name}_p_one_tail"] = p
        r[f"{name}_reject_h0"] = bool(p < 0.05)

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in r.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")