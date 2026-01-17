# PyRival Supplement

This folder contains important algorithms and data structures that complement the main PyRival library.

## 📁 Folder Structure

```
pyrival_supplement/
├── greedy/
│   └── greedy.py                    # Greedy algorithm patterns
├── dynamic_programming/
│   └── dp_patterns.py              # Common DP problems
├── backtracking/
│   └── backtracking.py             # Backtracking algorithms
├── divide_conquer/
│   └── divide_conquer.py           # Divide and conquer patterns
└── sliding_window/
    └── sliding_window.py           # Sliding window techniques
```

## 🎯 What's Included

### Greedy Algorithms (`greedy/`)
- Activity Selection
- Fractional Knapsack
- Huffman Encoding
- Job Sequencing with Deadlines
- Coin Change (Greedy approach)
- Interval Scheduling Maximization

### Dynamic Programming (`dynamic_programming/`)
- 0/1 Knapsack
- Unbounded Knapsack
- Coin Change (Min coins & Ways)
- Longest Common Subsequence (LCS)
- Edit Distance (Levenshtein)
- Longest Palindromic Subsequence
- Matrix Chain Multiplication
- Subset Sum
- Partition Equal Subset Sum
- Egg Drop Problem
- Maximum Subarray Sum (Kadane's)
- Maximum Product Subarray

### Backtracking (`backtracking/`)
- Generate Permutations
- Generate Combinations
- Generate Subsets (Power Set)
- N-Queens Problem
- Sudoku Solver
- Word Search in Grid
- Generate Valid Parentheses
- Letter Combinations
- Palindrome Partitioning
- Combination Sum

### Divide and Conquer (`divide_conquer/`)
- Merge Sort
- Quick Sort
- Quick Select (Kth smallest)
- Count Inversions
- Closest Pair of Points
- Strassen Matrix Multiplication
- Maximum Subarray (Divide & Conquer)

### Sliding Window (`sliding_window/`)
- Maximum Sum Subarray of Size K
- Longest Substring Without Repeating Characters
- Minimum Window Substring
- Longest Substring with K Distinct Characters
- Maximum of All Subarrays of Size K
- Count Subarrays with Sum K

## 🚀 Installation

1. Download this folder
2. Place it in your PyRival directory:
   ```
   PyRival/
   ├── pyrival/          # Original PyRival
   └── pyrival_supplement/  # This supplement
   ```

3. Import and use:
   ```python
   from pyrival_supplement.greedy.greedy import activity_selection
   from pyrival_supplement.dynamic_programming.dp_patterns import knapsack_01
   from pyrival_supplement.backtracking.backtracking import solve_n_queens
   ```

## 📖 Usage Examples

### Greedy - Activity Selection
```python
from pyrival_supplement.greedy.greedy import activity_selection

activities = [(1, 3), (2, 5), (4, 7), (1, 8), (5, 9), (8, 10)]
selected = activity_selection(activities)
print(selected)  # [(1, 3), (4, 7), (8, 10)]
```

### DP - 0/1 Knapsack
```python
from pyrival_supplement.dynamic_programming.dp_patterns import knapsack_01

weights = [1, 2, 3]
values = [10, 15, 40]
capacity = 6
max_value = knapsack_01(weights, values, capacity)
print(max_value)  # 65
```

### Backtracking - N-Queens
```python
from pyrival_supplement.backtracking.backtracking import solve_n_queens

solutions = solve_n_queens(4)
print(f"Found {len(solutions)} solutions")
for solution in solutions:
    for row in solution:
        print(row)
    print()
```

## 🔗 Integration with PyRival

These algorithms complement PyRival's existing modules:
- Use with `pyrival.graphs` for graph-based DP
- Combine with `pyrival.data_structures` for optimized solutions
- Leverage `pyrival.algebra` for number theory in DP problems

## 📝 Notes

- All algorithms include time complexity analysis
- Code is optimized for competitive programming
- Examples included in each file's `__main__` block
- Follow similar coding style as main PyRival library

## 🤝 Contributing

To add more algorithms to this supplement:
1. Follow the existing code structure
2. Include docstrings with time/space complexity
3. Add example usage in `__main__` block
4. Update this README

## 📚 References

These implementations are based on common competitive programming patterns and are designed to work seamlessly with PyRival.

---

**Note**: This is a supplement to [PyRival](https://github.com/cheran-senthil/PyRival). Please star the original repository!
