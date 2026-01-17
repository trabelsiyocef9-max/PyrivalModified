# pyrival_supplement/dynamic_programming/dp_patterns.py
"""
Dynamic Programming Common Patterns
Essential DP algorithms for competitive programming
"""

def knapsack_01(weights, values, capacity):
    """
    0/1 Knapsack Problem
    Time: O(n * capacity), Space: O(capacity)
    
    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity
    Returns:
        Maximum value achievable
    """
    n = len(weights)
    dp = [0] * (capacity + 1)
    
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]


def unbounded_knapsack(weights, values, capacity):
    """
    Unbounded Knapsack - Unlimited items of each type
    Time: O(n * capacity)
    """
    dp = [0] * (capacity + 1)
    
    for w in range(1, capacity + 1):
        for i in range(len(weights)):
            if weights[i] <= w:
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]


def coin_change_min(coins, amount):
    """
    Coin Change - Minimum coins needed
    Time: O(n * amount)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_ways(coins, amount):
    """
    Coin Change - Number of ways to make amount
    Time: O(n * amount)
    """
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]


def longest_common_subsequence(s1, s2):
    """
    Longest Common Subsequence (LCS)
    Time: O(n * m), Space: O(min(n, m))
    """
    if len(s1) < len(s2):
        s1, s2 = s2, s1
    
    m, n = len(s1), len(s2)
    prev = [0] * (n + 1)
    
    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev = curr
    
    return prev[n]


def edit_distance(s1, s2):
    """
    Edit Distance (Levenshtein Distance)
    Time: O(n * m), Space: O(min(n, m))
    """
    m, n = len(s1), len(s2)
    
    if m < n:
        s1, s2 = s2, s1
        m, n = n, m
    
    prev = list(range(n + 1))
    
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev = curr
    
    return prev[n]


def longest_palindromic_subsequence(s):
    """
    Longest Palindromic Subsequence
    Time: O(n^2)
    """
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    for i in range(n):
        dp[i][i] = 1
    
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    
    return dp[0][n-1]


def matrix_chain_multiplication(dimensions):
    """
    Matrix Chain Multiplication - Minimum scalar multiplications
    Time: O(n^3)
    
    Args:
        dimensions: List where matrix i has dimensions[i-1] x dimensions[i]
    """
    n = len(dimensions) - 1
    dp = [[0] * n for _ in range(n)]
    
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = (dp[i][k] + dp[k+1][j] + 
                       dimensions[i] * dimensions[k+1] * dimensions[j+1])
                dp[i][j] = min(dp[i][j], cost)
    
    return dp[0][n-1]


def subset_sum(arr, target):
    """
    Subset Sum - Check if subset with given sum exists
    Time: O(n * target)
    """
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in arr:
        for i in range(target, num - 1, -1):
            dp[i] = dp[i] or dp[i - num]
    
    return dp[target]


def partition_equal_subset_sum(arr):
    """
    Partition into two subsets with equal sum
    Time: O(n * sum)
    """
    total = sum(arr)
    if total % 2:
        return False
    
    return subset_sum(arr, total // 2)


def egg_drop(eggs, floors):
    """
    Egg Drop Problem - Minimum trials in worst case
    Time: O(eggs * floors^2)
    """
    dp = [[float('inf')] * (floors + 1) for _ in range(eggs + 1)]
    
    for i in range(eggs + 1):
        dp[i][0] = 0
        dp[i][1] = 1
    
    for j in range(floors + 1):
        dp[1][j] = j
    
    for i in range(2, eggs + 1):
        for j in range(2, floors + 1):
            for k in range(1, j + 1):
                trials = 1 + max(dp[i-1][k-1], dp[i][j-k])
                dp[i][j] = min(dp[i][j], trials)
    
    return dp[eggs][floors]


def max_subarray_sum(arr):
    """
    Maximum Subarray Sum (Kadane's Algorithm)
    Time: O(n)
    """
    max_sum = float('-inf')
    current_sum = 0
    
    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum


def max_product_subarray(arr):
    """
    Maximum Product Subarray
    Time: O(n)
    """
    if not arr:
        return 0
    
    max_prod = min_prod = result = arr[0]
    
    for i in range(1, len(arr)):
        if arr[i] < 0:
            max_prod, min_prod = min_prod, max_prod
        
        max_prod = max(arr[i], max_prod * arr[i])
        min_prod = min(arr[i], min_prod * arr[i])
        result = max(result, max_prod)
    
    return result


# Example usage
if __name__ == "__main__":
    print("0/1 Knapsack:", knapsack_01([1, 2, 3], [10, 15, 40], 6))
    print("Coin Change Min:", coin_change_min([1, 2, 5], 11))
    print("LCS:", longest_common_subsequence("ABCDGH", "AEDFHR"))
    print("Edit Distance:", edit_distance("sunday", "saturday"))
    print("Max Subarray:", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
