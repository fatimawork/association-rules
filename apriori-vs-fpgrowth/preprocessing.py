
import pandas as pd
from pathlib import Path
from mlxtend.preprocessing import TransactionEncoder

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load transactions
df = pd.read_pickle(BASE_DIR / "transactions.pkl")

transactions = df["Items"].tolist()

# Create the encoder
encoder = TransactionEncoder()

# Transform transactions into binary data
encoded_data = encoder.fit_transform(transactions)

# Create a DataFrame
binary_df = pd.DataFrame(
    encoded_data,
    columns=encoder.columns_
)

# Display the result
print("BINARY TRANSACTION MATRIX")
print(binary_df.head(10))

print("\nMATRIX SHAPE")
print(binary_df.shape)

# Save the transformed dataset
binary_df.to_pickle(BASE_DIR / "binary_transactions.pkl")

print("\nBinary dataset saved successfully!")
