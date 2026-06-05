from src.loader import load_transactions
from src.categorizer import categorize

def analyze(df, pick="default"):
    df["month"] = df["date"].dt.to_period("M")
    expenses = df[df["amount"] < 0]
    summary = expenses.groupby(["month", "category"])["amount"].sum()
    biggest = expenses.sort_values("amount").head(5)
    if pick == "summary":
        return summary
    elif pick == "biggest":
        return biggest
    else:
        return f"{summary}\n{biggest}"

if __name__ == "__main__":
    df = load_transactions("data/sample_transactions.csv")
    df['category'] = df['description'].apply(categorize)
    print(analyze(df, "summary"))
    print("\n")
    print(analyze(df, "biggest"))
    print("\n")
    print(analyze(df))

