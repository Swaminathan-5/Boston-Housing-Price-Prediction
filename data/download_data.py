import pandas as pd
from sklearn.datasets import fetch_openml

def save_boston_csv(path="../data/boston.csv"):
    # Boston dataset is deprecated in sklearn, so we use fetch_openml
    boston = fetch_openml(name="boston", version=1, as_frame=True)
    df = boston.frame
    df.to_csv(path, index=False)
    print(f"Boston Housing dataset saved to {path}")

if __name__ == "__main__":
    save_boston_csv()