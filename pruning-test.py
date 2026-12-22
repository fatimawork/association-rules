from itertools import combinations

# Frequent itemsets of size 2
L2 = [
    {"A", "B"},
    {"A", "C"},
    {"A", "D"},
    {"B", "C"}
]

# Candidate to test
candidate = {"A", "B", "C"}

def can_be_frequent(candidate, previous_frequent_itemsets):

    # Generate all subsets of size k-1
    subsets = combinations(candidate, len(candidate) - 1)

    for subset in subsets:

        subset = set(subset)

        if subset not in previous_frequent_itemsets:
            return False

    return True


print(can_be_frequent(candidate, L2))