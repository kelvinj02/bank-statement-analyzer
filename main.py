from src.loader import load_transactions
from src.categorizer import categorize
from src.analyzer import analyze

if __name__ == "__main__":
    df = load_transactions("data/sample_transactions.csv")
    df["category"] = df["description"].apply(categorize)
    summary = analyze(df, "summary")
    expenses = analyze(df, "biggest")

    previous_month = set()
    print("=== Summary ===")
    for (month, category), amount in summary.items():
        if month not in previous_month:
            previous_month.add(month)
            print(month)
        print(f'\t{category:<15}\t${abs(amount):,.2f}')
    print("\n")
    print("Top expenses:")
    for index, item in expenses.iterrows():
        print(f"\t{item['month']}\t{item['description']:<20}\t${abs(item['amount']):,.2f}")

    #save the file
    summary.to_csv("data/summary.csv")
    expenses.to_csv("data/expenses.csv")
