
import pandas as pd
import time
from pathlib import Path
from statistics import median

from mlxtend.frequent_patterns import apriori, fpgrowth

# 1. Project directory
BASE_DIR = Path(__file__).resolve().parent

# 2. Load binary dataset
df = pd.read_pickle(BASE_DIR / "binary_transactions.pkl")

# 3. Define experimental thresholds
support_values = [0.05, 0.10, 0.20, 0.30]

# 4. Number of repetitions
repetitions = 5

results = []

# 5. Run experiments
for support in support_values:

    apriori_times = []
    fpgrowth_times = []

    apriori_result = None
    fpgrowth_result = None

    for repetition in range(repetitions):

        # Run Apriori
        start = time.perf_counter()

        apriori_result = apriori(
            df,
            min_support=support,
            use_colnames=True
        )

        end = time.perf_counter()

        apriori_times.append(end - start)

        # Run FP-Growth
        start = time.perf_counter()

        fpgrowth_result = fpgrowth(
            df,
            min_support=support,
            use_colnames=True
        )

        end = time.perf_counter()

        fpgrowth_times.append(end - start)

    # Calculate median execution time
    apriori_time = median(apriori_times)
    fpgrowth_time = median(fpgrowth_times)

    # Count frequent itemsets
    apriori_count = len(apriori_result)
    fpgrowth_count = len(fpgrowth_result)

    # Verify that both algorithms return the same patterns
    apriori_patterns = set(
        zip(
            apriori_result["itemsets"],
            apriori_result["support"]
        )
    )

    fpgrowth_patterns = set(
        zip(
            fpgrowth_result["itemsets"],
            fpgrowth_result["support"]
        )
    )

    same_results = apriori_patterns == fpgrowth_patterns

    # Store experimental results
    results.append({
        "min_support": support,
        "apriori_time": apriori_time,
        "fpgrowth_time": fpgrowth_time,
        "apriori_count": apriori_count,
        "fpgrowth_count": fpgrowth_count,
        "same_results": same_results
    })

# 6. Display comparison
results_df = pd.DataFrame(results)

print("\nEXPERIMENTAL RESULTS")
print(results_df.to_string(index=False))

# 7. Save results
results_df.to_csv(
    BASE_DIR / "comparison_results.csv",
    index=False
)

print("\nResults saved successfully!")
