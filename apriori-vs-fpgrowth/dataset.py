
import random
import pandas as pd
from pathlib import Path

# Make the experiment reproducible
random.seed(42)

# Available products
products = [
    "Bread",
    "Milk",
    "Butter",
    "Eggs",
    "Cheese",
    "Coffee",
    "Tea",
    "Sugar",
    "Rice",
    "Pasta"
]

# Define common product combinations
patterns = [
    ["Bread", "Milk", "Butter"],
    ["Bread", "Milk"],
    ["Milk", "Eggs"],
    ["Bread", "Butter"],
    ["Coffee", "Sugar"],
    ["Tea", "Sugar"],
    ["Rice", "Pasta"],
    ["Bread", "Milk", "Eggs"]
]

transactions = []

# Generate 1000 transactions
for i in range(1000):

    # Select one predefined pattern
    transaction = random.choice(patterns).copy()

    # Add random products occasionally
    for product in products:

        if product not in transaction and random.random() < 0.05:
            transaction.append(product)

    transactions.append(transaction)

# Display the first transactions
for i, transaction in enumerate(transactions[:10]):
    print(f"T{i + 1}: {transaction}")

# Save the dataset
df = pd.DataFrame({
    "Transaction": range(1, len(transactions) + 1),
    "Items": transactions
})


# Get the directory containing this Python file
BASE_DIR = Path(__file__).resolve().parent

# Save dataset in the project directory
file_path = BASE_DIR / "transactions.pkl"

df.to_pickle(file_path)

print("\nTotal transactions:", len(transactions))
print("Dataset saved successfully!")
print("File location:", file_path)