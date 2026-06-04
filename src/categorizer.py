from src.loader import load_transactions
CATEGORY_RULES = {
    "Income": ["SALARY"],
    "Coffee/Dining": ["STARBUCKS", "UBER EATS", "DOOR DASH"],
    "Groceries": ["WHOLE FOODS", "TRADER JOES", "VONS", "COSTCO", "TARGET"],
    "Transport": ["UBER", "LYFT", "METRO"],
    "Subscriptions": ["NETFLIX", "SPOTIFY"],
    "Utilities": ["PG&E"],
}
def categorize(description):
    for name, keywords in CATEGORY_RULES.items():
        if any(word in description.upper() for word in keywords):
            return name
    return "Other"

if __name__ == "__main__":
    df = load_transactions("../data/sample_transactions.csv")
    df["category"] = df["description"].apply(categorize)
    print(df.head(10))
    print("\n")
    print(df.info())