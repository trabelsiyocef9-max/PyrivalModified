# pyrival_supplement/greedy/greedy.py
"""
Greedy Algorithm Implementation and Examples
Common greedy algorithm patterns for competitive programming
"""

def activity_selection(activities):
    """
    Activity Selection Problem - Select maximum number of non-overlapping activities
    Time: O(n log n)
    
    Args:
        activities: List of (start, end) tuples
    Returns:
        List of selected activities
    """
    # Sort by end time
    activities = sorted(activities, key=lambda x: x[1])
    
    selected = []
    last_end = float('-inf')
    
    for start, end in activities:
        if start >= last_end:
            selected.append((start, end))
            last_end = end
    
    return selected


def fractional_knapsack(items, capacity):
    """
    Fractional Knapsack Problem
    Time: O(n log n)
    
    Args:
        items: List of (value, weight) tuples
        capacity: Maximum weight capacity
    Returns:
        Maximum value achievable
    """
    # Sort by value per weight ratio (descending)
    items = sorted(items, key=lambda x: x[0]/x[1], reverse=True)
    
    total_value = 0
    remaining = capacity
    
    for value, weight in items:
        if remaining >= weight:
            total_value += value
            remaining -= weight
        else:
            total_value += value * (remaining / weight)
            break
    
    return total_value


def huffman_encoding(frequencies):
    """
    Huffman Coding - Optimal prefix-free encoding
    Time: O(n log n)
    
    Args:
        frequencies: Dict mapping symbols to their frequencies
    Returns:
        Dict mapping symbols to their binary codes
    """
    import heapq
    
    # Build heap of (frequency, unique_id, node)
    heap = []
    counter = 0
    for symbol, freq in frequencies.items():
        heapq.heappush(heap, (freq, counter, symbol))
        counter += 1
    
    # Build Huffman tree
    while len(heap) > 1:
        freq1, _, node1 = heapq.heappop(heap)
        freq2, _, node2 = heapq.heappop(heap)
        
        merged = (node1, node2)
        heapq.heappush(heap, (freq1 + freq2, counter, merged))
        counter += 1
    
    # Generate codes
    def generate_codes(node, prefix=''):
        if isinstance(node, str):
            return {node: prefix}
        
        codes = {}
        left, right = node
        codes.update(generate_codes(left, prefix + '0'))
        codes.update(generate_codes(right, prefix + '1'))
        return codes
    
    if heap:
        return generate_codes(heap[0][2])
    return {}


def job_sequencing(jobs, deadline_limit):
    """
    Job Sequencing Problem - Maximize profit with deadlines
    Time: O(n^2)
    
    Args:
        jobs: List of (job_id, deadline, profit) tuples
        deadline_limit: Maximum deadline to consider
    Returns:
        (selected_jobs, total_profit)
    """
    # Sort by profit (descending)
    jobs = sorted(jobs, key=lambda x: x[2], reverse=True)
    
    # Track available slots
    slots = [-1] * deadline_limit
    selected = []
    total_profit = 0
    
    for job_id, deadline, profit in jobs:
        # Find latest available slot before deadline
        for slot in range(min(deadline - 1, deadline_limit - 1), -1, -1):
            if slots[slot] == -1:
                slots[slot] = job_id
                selected.append(job_id)
                total_profit += profit
                break
    
    return selected, total_profit


def coin_change_greedy(coins, amount):
    """
    Coin Change (Greedy) - Works for canonical coin systems
    Time: O(n)
    Note: This is greedy and may not give optimal solution for all coin systems
    
    Args:
        coins: Sorted list of coin denominations (descending)
        amount: Target amount
    Returns:
        List of coins used
    """
    result = []
    
    for coin in coins:
        while amount >= coin:
            result.append(coin)
            amount -= coin
    
    return result if amount == 0 else None


def interval_scheduling_maximization(intervals):
    """
    Interval Scheduling Maximization
    Time: O(n log n)
    
    Args:
        intervals: List of (start, end, value) tuples
    Returns:
        Maximum value achievable with non-overlapping intervals
    """
    # Sort by end time
    intervals = sorted(intervals, key=lambda x: x[1])
    
    max_value = 0
    last_end = float('-inf')
    
    for start, end, value in intervals:
        if start >= last_end:
            max_value += value
            last_end = end
    
    return max_value


# Example usage
if __name__ == "__main__":
    # Activity Selection
    activities = [(1, 3), (2, 5), (4, 7), (1, 8), (5, 9), (8, 10)]
    print("Activity Selection:", activity_selection(activities))
    
    # Fractional Knapsack
    items = [(60, 10), (100, 20), (120, 30)]  # (value, weight)
    print("Fractional Knapsack:", fractional_knapsack(items, 50))
    
    # Huffman Coding
    frequencies = {'a': 5, 'b': 9, 'c': 12, 'd': 13, 'e': 16, 'f': 45}
    print("Huffman Codes:", huffman_encoding(frequencies))
    
    # Job Sequencing
    jobs = [(1, 4, 20), (2, 1, 10), (3, 1, 40), (4, 1, 30)]
    print("Job Sequencing:", job_sequencing(jobs, 4))
    
    # Coin Change
    coins = [25, 10, 5, 1]
    print("Coin Change:", coin_change_greedy(coins, 63))
