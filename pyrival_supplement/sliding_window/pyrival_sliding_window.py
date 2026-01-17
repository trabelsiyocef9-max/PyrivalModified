# pyrival_supplement/sliding_window/sliding_window.py
"""
Sliding Window Techniques
Common sliding window patterns for arrays and strings
"""

from collections import defaultdict, deque


def max_sum_subarray(arr, k):
    """
    Maximum sum of subarray of size k
    Time: O(n)
    """
    if len(arr) < k:
        return None
    
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum


def longest_substring_without_repeating(s):
    """
    Longest substring without repeating characters
    Time: O(n)
    """
    char_index = {}
    max_length = 0
    start = 0
    
    for end in range(len(s)):
        if s[end] in char_index and char_index[s[end]] >= start:
            start = char_index[s[end]] + 1
        
        char_index[s[end]] = end
        max_length = max(max_length, end - start + 1)
    
    return max_length


def min_window_substring(s, t):
    """
    Minimum window substring containing all characters of t
    Time: O(n + m)
    """
    if not s or not t:
        return ""
    
    target_counts = defaultdict(int)
    for char in t:
        target_counts[char] += 1
    
    required = len(target_counts)
    formed = 0
    window_counts = defaultdict(int)
    
    left = 0
    min_len = float('inf')
    min_left = 0
    
    for right in range(len(s)):
        char = s[right]
        window_counts[char] += 1
        
        if char in target_counts and window_counts[char] == target_counts[char]:
            formed += 1
        
        while formed == required and left <= right:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_left = left
            
            char = s[left]
            window_counts[char] -= 1
            if char in target_counts and window_counts[char] < target_counts[char]:
                formed -= 1
            
            left += 1
    
    return s[min_left:min_left + min_len] if min_len != float('inf') else ""


def longest_substring_k_distinct(s, k):
    """
    Longest substring with at most k distinct characters
    Time: O(n)
    """
    if k == 0 or not s:
        return 0
    
    char_count = defaultdict(int)
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char_count[s[right]] += 1
        
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


def max_of_subarrays(arr, k):
    """
    Maximum of all subarrays of size k
    Time: O(n)
    """
    if not arr or k <= 0:
        return []
    
    dq = deque()
    result = []
    
    for i in range(len(arr)):
        # Remove elements outside window
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        
        # Remove smaller elements from back
        while dq and arr[dq[-1]] < arr[i]:
            dq.pop()
        
        dq.append(i)
        
        # Add to result when window is full
        if i >= k - 1:
            result.append(arr[dq[0]])
    
    return result


def min_of_subarrays(arr, k):
    """
    Minimum of all subarrays of size k
    Time: O(n)
    """
    if not arr or k <= 0:
        return []
    
    dq = deque()
    result = []
    
    for i in range(len(arr)):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        
        while dq and arr[dq[-1]] > arr[i]:
            dq.pop()
        
        dq.append(i)
        
        if i >= k - 1:
            result.append(arr[dq[0]])
    
    return result


def count_subarrays_sum_k(arr, k):
    """
    Count subarrays with sum equal to k
    Time: O(n)
    """
    prefix_sum = 0
    count = 0
    sum_count = defaultdict(int)
    sum_count[0] = 1
    
    for num in arr:
        prefix_sum += num
        
        if prefix_sum - k in sum_count:
            count += sum_count[prefix_sum - k]
        
        sum_count[prefix_sum] += 1
    
    return count


def longest_subarray_sum_k(arr, k):
    """
    Longest subarray with sum equal to k (works for positive and negative)
    Time: O(n)
    """
    prefix_sum = 0
    max_length = 0
    sum_index = {0: -1}
    
    for i in range(len(arr)):
        prefix_sum += arr[i]
        
        if prefix_sum - k in sum_index:
            max_length = max(max_length, i - sum_index[prefix_sum - k])
        
        if prefix_sum not in sum_index:
            sum_index[prefix_sum] = i
    
    return max_length


def longest_subarray_sum_atmost_k(arr, k):
    """
    Longest subarray with sum at most k (positive numbers only)
    Time: O(n)
    """
    left = 0
    current_sum = 0
    max_length = 0
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        while current_sum > k and left <= right:
            current_sum -= arr[left]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


def min_size_subarray_sum(arr, target):
    """
    Minimum size subarray with sum >= target
    Time: O(n)
    """
    left = 0
    current_sum = 0
    min_length = float('inf')
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1
    
    return min_length if min_length != float('inf') else 0


def fruits_into_baskets(fruits):
    """
    Maximum fruits in two baskets (at most 2 types)
    Time: O(n)
    """
    fruit_count = defaultdict(int)
    left = 0
    max_fruits = 0
    
    for right in range(len(fruits)):
        fruit_count[fruits[right]] += 1
        
        while len(fruit_count) > 2:
            fruit_count[fruits[left]] -= 1
            if fruit_count[fruits[left]] == 0:
                del fruit_count[fruits[left]]
            left += 1
        
        max_fruits = max(max_fruits, right - left + 1)
    
    return max_fruits


def find_anagrams(s, p):
    """
    Find all anagrams of p in s
    Time: O(n)
    """
    if len(p) > len(s):
        return []
    
    p_count = defaultdict(int)
    for char in p:
        p_count[char] += 1
    
    window_count = defaultdict(int)
    result = []
    k = len(p)
    
    for i in range(len(s)):
        window_count[s[i]] += 1
        
        if i >= k:
            if window_count[s[i-k]] == 1:
                del window_count[s[i-k]]
            else:
                window_count[s[i-k]] -= 1
        
        if window_count == p_count:
            result.append(i - k + 1)
    
    return result


def longest_repeating_character_replacement(s, k):
    """
    Longest substring with same character after k replacements
    Time: O(n)
    """
    char_count = defaultdict(int)
    left = 0
    max_length = 0
    max_count = 0
    
    for right in range(len(s)):
        char_count[s[right]] += 1
        max_count = max(max_count, char_count[s[right]])
        
        # If replacements needed > k, shrink window
        while (right - left + 1) - max_count > k:
            char_count[s[left]] -= 1
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


# Example usage
if __name__ == "__main__":
    print("Max Sum Subarray:", max_sum_subarray([1, 4, 2, 10, 23, 3, 1, 0, 20], 4))
    print("Longest Substring No Repeat:", longest_substring_without_repeating("abcabcbb"))
    print("Min Window:", min_window_substring("ADOBECODEBANC", "ABC"))
    print("Longest K Distinct:", longest_substring_k_distinct("araaci", 2))
    print("Max of Subarrays:", max_of_subarrays([1, 3, -1, -3, 5, 3, 6, 7], 3))
    print("Count Subarrays Sum K:", count_subarrays_sum_k([1, 1, 1], 2))
    print("Find Anagrams:", find_anagrams("cbaebabacd", "abc"))
