
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Locate project files
BASE_DIR = Path(__file__).resolve().parent

# 2. Load experimental results
df = pd.read_csv(BASE_DIR / "comparison_results.csv")

# 3. Calculate performance ratio
df["performance_ratio"] = (
    df["fpgrowth_time"] / df["apriori_time"]
)

# 4. Display performance ratio
print("\nPERFORMANCE RATIO")
print(
    df[["min_support", "performance_ratio"]]
    .to_string(index=False)
)

# 5. Plot execution time
plt.figure(figsize=(8, 5))

plt.plot(
    df["min_support"],
    df["apriori_time"],
    marker="o",
    label="Apriori"
)

plt.plot(
    df["min_support"],
    df["fpgrowth_time"],
    marker="s",
    label="FP-Growth"
)

plt.xlabel("Minimum Support")
plt.ylabel("Execution Time (seconds)")
plt.title("Apriori vs FP-Growth - Execution Time")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(BASE_DIR / "execution_time.png", dpi=300)
plt.show()

# 6. Plot number of frequent itemsets
plt.figure(figsize=(8, 5))

plt.plot(
    df["min_support"],
    df["apriori_count"],
    marker="o",
    label="Apriori"
)

plt.plot(
    df["min_support"],
    df["fpgrowth_count"],
    marker="s",
    label="FP-Growth"
)

plt.xlabel("Minimum Support")
plt.ylabel("Number of Frequent Itemsets")
plt.title("Frequent Itemsets Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(BASE_DIR / "frequent_itemsets.png", dpi=300)
plt.show()

print("\nGraphs saved successfully!")
