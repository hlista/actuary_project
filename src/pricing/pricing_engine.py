import pandas as pd

def calculate_pricing(
    policyholders: pd.DataFrame,
    losses: pd.DataFrame,
    expenese_load: float = 0.2,
    profit_margin: float = 0.1
) -> pd.DataFrame:
  df = policyholders.merge(losses, on="policyholder_id", how="left")
  df["expected_loss"] = df["risk_score"] * 600
  df["premium"] = df["expected_loss"] * (1 + expenese_load + profit_margin)
  df["actual_loss"] = df["total_loss"]
  df["profit"] = df["premium"] - df["actual_loss"]
  df["loss_ratio"] = df["actual_loss"] / df["premium"]

  return df[[
    "policyholder_id",
    "age",
    "location_type",
    "annual_mileage",
    "prior_claims",
    "vehicle_type",
    "risk_score",
    "num_claims",
    "expected_loss",
    "premium",
    "actual_loss",
    "profit",
    "loss_ratio"
  ]]

def main():
  policyholders_path = "data/raw/policyholders.csv"
  losses_path = "data/processed/policyholder_losses.csv"
  output_path = "data/processed/pricing_results.csv"

  policyholders = pd.read_csv(policyholders_path)
  losses = pd.read_csv(losses_path)

  pricing_df = calculate_pricing(policyholders, losses)
  pricing_df.to_csv(output_path, index=False)
  print(f"Saved pricing analysis for {len(pricing_df)} policyholders to {output_path}")

if __name__ == "__main__":
  main()