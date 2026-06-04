import pandas as pd

def load_transactions(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["description"] = df["description"].str.strip().str.upper()
    return df

if __name__ == "__main__":
    df = load_transactions("../data/sample_transactions.csv")
    print(df.head(10))
    print("\n")
    print(df.info())