
import pandas as pd
from pathlib import Path

# 1. Locate the dataset
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "transactions.pkl"

# 2. Load the dataset
df = pd.read_pickle(file_path)

# 3. Display the first 5 transactions
print("FIRST TRANSACTIONS")
print(df.head())

# 4. Number of transactions
print("\nNUMBER OF TRANSACTIONS")
print(len(df))

# 5. Number of unique products
all_products = set()

for transaction in df["Items"]:
    all_products.update(transaction)

print("\nNUMBER OF UNIQUE PRODUCTS")
print(len(all_products))

print("\nPRODUCTS")
print(sorted(all_products))

# 6. Calculate transaction lengths
df["Transaction_Length"] = df["Items"].apply(len)

print("\nTRANSACTION LENGTH STATISTICS")
print(df["Transaction_Length"].describe())

# 7. Count individual product occurrences
product_counts = {}

for transaction in df["Items"]:
    for item in transaction:
        product_counts[item] = product_counts.get(item, 0) + 1

# 8. Calculate support for each product
product_support = {
    item: count / len(df)
    for item, count in product_counts.items()
}

support_df = pd.DataFrame(
    list(product_support.items()),
    columns=["Product", "Support"]
)

support_df = support_df.sort_values(
    by="Support",
    ascending=False
)

print("\nPRODUCT SUPPORT")
print(support_df.to_string(index=False))
