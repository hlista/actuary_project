import os
import pandas as pd
import matplotlib.pyplot as plt

def save_loss_ratio_by_location(output_dir: str) -> None:
  df = pd.read_csv("outputs/tables/profit_by_location.csv")

  plt.figure(figsize=(8, 5))
  plt.bar(df["location_type"], df["loss_ratio"])
  plt.title("Loss Ratio by Location Type")
  plt.xlabel("Location Type")
  plt.ylabel("Loss Ratio")
  plt.tight_layout()
  plt.savefig(os.path.join(output_dir, "loss_ratio_by_location.png"))
  plt.close()

def save_profit_by_vehicle(output_dir: str) -> None:
  df = pd.read_csv("outputs/tables/profit_by_vehicle.csv")

  plt.figure(figsize=(8, 5))
  plt.bar(df["vehicle_type"], df["avg_profit"])
  plt.title("Average Profit by Vehicle Type")
  plt.xlabel("Vehicle Type")
  plt.ylabel("Average Profit")
  plt.tight_layout()
  plt.savefig(os.path.join(output_dir, "profit_by_vehicle.png"))
  plt.close()

def save_loss_distribution(output_dir: str) -> None:
  df = pd.read_csv("data/processed/pricing_results.csv")

  losses = df[df["actual_loss"] > 0]["actual_loss"]
  plt.figure(figsize=(8, 5))
  plt.hist(losses, bins=40)
  plt.title("Distribution of Positive Actual Losses")
  plt.xlabel("Actual Loss")
  plt.ylabel("Policy Count")
  plt.tight_layout()
  plt.savefig(os.path.join(output_dir, "loss_distribution.png"))
  plt.close()

def save_premium_vs_loss(output_dir: str) -> None:
  df = pd.read_csv("data/processed/pricing_results.csv")

  plt.figure(figsize=(8, 5))
  plt.scatter(df["premium"], df["actual_loss"], alpha=0.3)

  plt.plot([0, df["premium"].max()], [0, df["actual_loss"].max()])
  plt.title("Premium vs Actual Loss")
  plt.xlabel("Premium")
  plt.ylabel("Actual Loss")
  plt.tight_layout()
  plt.savefig(os.path.join(output_dir, "premium_vs_loss.png"))
  plt.close()

def save_claim_count_distribution(output_dir: str) -> None:
  df = pd.read_csv("data/processed/pricing_results.csv")

  claim_counts = df["num_claims"].value_counts().sort_index()

  plt.figure(figsize=(8, 5))
  plt.bar(claim_counts.index.astype(str), claim_counts.values)
  plt.title("Claim Count Distribution")
  plt.xlabel("Number of Claims")
  plt.ylabel("Policy Count")
  plt.tight_layout()
  plt.savefig(os.path.join(output_dir, "claim_count_distribution.png"))
  plt.close()

def main():
  output_dir = "outputs/charts"
  os.makedirs(output_dir, exist_ok=True)

  save_loss_ratio_by_location(output_dir)
  save_profit_by_vehicle(output_dir)
  save_loss_distribution(output_dir)
  save_premium_vs_loss(output_dir)
  save_claim_count_distribution(output_dir)

  print(f"Saved charts to {output_dir}")

if __name__ == "__main__":
  main()