import numpy as np
import pandas as pd

def simulate_claims(policyholders: pd.DataFrame, seed: int = 42) -> pd.DataFrame:
  rng = np.random.default_rng(seed)
  
  results = []

  for _, row in policyholders.iterrows():
    policyholder_id = row["policyholder_id"]
    risk_score = row["risk_score"]

    claim_lambda = risk_score * 0.8

    num_claims = rng.poisson(claim_lambda)

    if num_claims > 0:
      severity_mean = 8.8 + 0.15 * risk_score
      severity_sigma = 0.75
      claim_amounts = rng.lognormal(
        mean=severity_mean,
        sigma=severity_sigma,
        size=num_claims
      )
      total_loss = claim_amounts.sum()
      average_claim_size = claim_amounts.mean()
    else:
      total_loss = 0.0
      average_claim_size = 0.0
    results.append({
      "policyholder_id": policyholder_id,
      "num_claims": num_claims,
      "total_loss": round(total_loss, 2),
      "average_claim_size": round(average_claim_size, 2)
    })
  return pd.DataFrame(results)

def main():
  input_path = "data/raw/policyholders.csv"
  output_path = "data/processed/policyholder_losses.csv"

  policyholders = pd.read_csv(input_path)
  losses = simulate_claims(policyholders)
  losses.to_csv(output_path, index=False)
  print(f"Saved {len(losses)} rows to {output_path}")

if __name__ == "__main__":
  main()
