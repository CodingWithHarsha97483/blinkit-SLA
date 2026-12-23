import os
import sys
sys.path.insert(0, ".")
from helpers import ols_report, fmt
from part_a import build_clean
import pandas as pd

if __name__ == "__main__":
    df, _ = build_clean()
    os.makedirs("outputs", exist_ok=True)
    r = {}

    # C.1: check for predictors that overlap, then fit two models
    all_predictors = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    corr = df[all_predictors].corr()
    r["corr_riders_evening_peak"] = corr.loc["riders_per_open_order", "evening_peak"]
    r["corr_items_distance"] = corr.loc["items", "distance_km"]

    full, full_r2, _ = ols_report(df[all_predictors], df["delivery_min"])
    r["full_model_r2"] = full_r2
    r["full_model_coef_evening_peak"] = full.loc["evening_peak", "coef"]
    r["full_model_coef_riders"] = full.loc["riders_per_open_order", "coef"]

    predictors = ["items", "distance_km", "evening_peak", "fruits_veg"]
    table, r2, n = ols_report(df[predictors], df["delivery_min"])
    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    r["model_n"] = n
    r["model_r2"] = r2
    for term in ["intercept"] + predictors:
        r[f"coef_{term}"] = table.loc[term, "coef"]
        r[f"p_{term}"] = table.loc[term, "p_value"]

    # C.2: minutes saved by each fix, largest first
    fixes = {
        "evening_peak_capacity": r["coef_evening_peak"] * df["evening_peak"].sum(),
        "fruits_veg_picking": r["coef_fruits_veg"] * df["fruits_veg"].sum(),
        "shorter_radius_0_5km": r["coef_distance_km"] * 0.5 * n,
    }
    ranked = sorted(fixes.items(), key=lambda item: item[1], reverse=True)
    for i, (name, minutes) in enumerate(ranked, start=1):
        r[f"fix_rank_{i}"] = name
        r[f"fix_rank_{i}_minutes_saved"] = float(minutes)

    # What the model misses
    def predict(row):
        total = table.loc["intercept", "coef"]
        for term in predictors:
            total += table.loc[term, "coef"] * row[term]
        return total

    df["residual"] = df["delivery_min"] - df.apply(predict, axis=1)
    residuals = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    residuals.to_frame().to_csv("outputs/part_c_residual_by_cluster.csv",
                                index_label="cluster", float_format="%.4f")

    flagged = sorted(residuals[residuals > 0.5].index)
    r["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    r["top_residual_cluster"] = residuals.index[0]
    r["top_residual_cluster_mean"] = residuals.iloc[0]

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in r.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")