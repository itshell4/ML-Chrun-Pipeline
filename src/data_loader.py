import pandas as pd

def load_data(path="data/telco_churn.csv"):
    df = pd.read_csv(path)
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce")
    df.dropna(inplace=True)
    df["Churn"] = (df["Churn"] == "Yes").astype(int)
    return df