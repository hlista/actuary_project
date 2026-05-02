import numpy as np
import pandas as pd

def generate_policyholders(n=10000):
  np.random.seed(42)
  df = pd.DataFrame({
    "policyholder_id": range(n),
    "age": np.round(
      np.clip(np.random.normal(40, 12, n), 18, 80)
    ).astype(int),
    "annual_mileage": np.round(
      np.clip(np.random.lognormal(mean=9, sigma=0.5, size=n), 1000, 50000)
    ).astype(int),
    "prior_claims": np.random.poisson(lam=0.5, size=n),
    "location_type": np.random.choice(["urban", "suburban", "rural"], size=n, p=[0.4, 0.4, 0.2]),
    "vehicle_type": np.random.choice(["sedan", "SUV", "truck"], size=n)    
  })

  location_factor = df["location_type"].map({
    "rural": 0.9,
    "suburban": 1.0,
    "urban": 1.5
  })

  vehicle_factor = df["vehicle_type"].map({
    "sedan": 0.95,
    "SUV": 1.00,
    "truck": 1.10
  })

  base_risk = 1.0

  age_factor = np.where(
    df["age"] < 25,
    1.35,
    np.where(df["age"] < 65, 1.2, 1.0)
  )

  mileage_factor = df["annual_mileage"] / 12000

  prior_claims_factor = 1 + (0.25 * df["prior_claims"])

  df["risk_score"] = (
    base_risk *
    age_factor *
    mileage_factor *
    prior_claims_factor *
    location_factor *
    vehicle_factor
  )

  return df

def save_to_csv(df, path="data/raw/policyholders.csv"):
  df.to_csv(path, index=False)

if __name__ == "__main__":
  df = generate_policyholders(10000)
  save_to_csv(df)