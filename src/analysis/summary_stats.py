import os
import pandas as pd

def add_age_band(df: pd.DataFrame) -> pd.DataFrame:
  df = df.copy()
  bins = [0, 24, 34, 44, 54, 64, 120]
  labels = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
  df["age_band"] = pd.cut(
    df["age"],
    bins=bins,
    labels=labels,
    right=True
  )
  return df

def summarize_by_segment(df: pd.DataFrame, segment_column: str) -> pd.DataFrame:
  summary = (
    df.groupby(segment_column, observed=True)
    .agg(
      policy_count=("policyholder_id", "count"),
      total_premium=("premium", "sum"),
      total_actual_loss=("actual_loss", "sum"),
      total_profit=("profit", "sum"),
      avg_premium=("premium", "mean"),
      avg_actual_loss=("actual_loss", "mean"),
      avg_profit=("profit", "mean"),
      total_claims=("num_claims", "sum"),
    )
    .reset_index()
  )
  summary["loss_ratio"] = (
    summary["total_actual_loss"] / summary["total_premium"]
  )

  summary["claim_rate"] = (
    summary["total_claims"] / summary["policy_count"]
  )

  money_columns = [
    "total_premium",
    "total_actual_loss",
    "total_profit",
    "avg_premium",
    "avg_actual_loss",
    "avg_profit"
  ]

  summary[money_columns] = summary[money_columns].round(2)
  summary["loss_ratio"] = summary["loss_ratio"].round(4)
  summary["claim_rate"] = summary["claim_rate"].round(4)

  return summary

def main():
  input_path = "data/processed/pricing_results.csv"
  output_dir = "outputs/tables"
  os.makedirs(output_dir, exist_ok=True)

  df = pd.read_csv(input_path)
  df = add_age_band(df)

  summaries = {
    "profit_by_location.csv": summarize_by_segment(df, "location_type"),
    "profit_by_vehicle.csv": summarize_by_segment(df, "vehicle_type"),
    "profit_by_age_band.csv": summarize_by_segment(df, "age_band")
  }

  for filename, summary_df in summaries.items():
    output_path = os.path.join(output_dir, filename)
    summary_df.to_csv(output_path, index=False)
    print(f"Saved summary statistics to {output_path}")

if __name__ == "__main__":
  main()