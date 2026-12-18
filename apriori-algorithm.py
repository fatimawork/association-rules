
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules

transactions = [
    ["Bread", "Milk"],
    ["Bread", "Diaper", "Beer", "Eggs"],
    ["Milk", "Diaper", "Beer", "Coke"],
    ["Bread", "Milk", "Diaper", "Beer"],
    ["Bread", "Milk", "Diaper", "Coke"]
]

print("Number of transactions:", len(transactions))

for i, transaction in enumerate(transactions, start=1):
    print(f"T{i}: {transaction}")


encoder = TransactionEncoder()

# Learn all possible items and transform transactions
encoded_data = encoder.fit(transactions).transform(transactions)

# Create a DataFrame
df = pd.DataFrame(
    encoded_data,
    columns=encoder.columns_
)

print(df)


frequent_itemsets = apriori(
    df,
    min_support=0.40,
    use_colnames=True
)

print(frequent_itemsets)


rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.60
)

print(
    rules[
        ["antecedents", "consequents",
         "support", "confidence", "lift"]
    ]
)

interesting_rules = rules[
    (rules["confidence"] >= 0.70) &
    (rules["lift"] > 1)
]

interesting_rules = interesting_rules.sort_values(
    by="lift",
    ascending=False
)

print(
    interesting_rules[
        ["antecedents", "consequents",
         "support", "confidence", "lift"]
    ]
)
