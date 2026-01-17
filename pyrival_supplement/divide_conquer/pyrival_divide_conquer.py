# pyrival_supplement/divide_conquer/divide_conquer.py
"""
Divide and Conquer Algorithms
Classic divide and conquer patterns
"""

def merge_sort(arr):
    """
    Merge Sort
    Time: O(n log n), Space: O(n)
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    """
    Quick Sort
    Time: O(n log n) average, O(n^2) worst, Space: O(log n)
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


def quick_select(arr, k):
    """
    Quick Select - Find kth smallest element
    Time: O(n) average, O(n^2) worst
    
    Args:
        arr: Input array
        k: Find kth smallest (0-indexed)
    """
    if len(arr) == 1:
        return arr[0]
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    if k < len(left):
        return quick_select(left, k)
    elif k < len(left) + len(middle):
        return middle[0]
    else:
        return quick_select(right, k - len(left) - len(middle))


def count_inversions(arr):
    """
    Count Inversions using Merge Sort
    Time: O(n log n)
    
    Returns number of pairs (i, j) where i < j and arr[i] > arr[j]
    """
    def merge_count(left, right):
        result = []
        count = 0
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                count += len(left) - i
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result, count
    
    def sort_count(arr):
        if len(arr) <= 1:
            return arr, 0
        
        mid = len(arr) // 2
        left, left_inv = sort_count(arr[:mid])
        right, right_inv = sort_count(arr[mid:])
        merged, split_inv = merge_count(left, right)
        
        return merged, left_inv + right_inv + split_inv
    
    _, inversions = sort_count(arr)
    return inversions


def closest_pair_points(points):
    """
    Closest Pair of Points in 2D
    Time: O(n log n)
    
    Args:
        points: List of (x, y) tuples
    """
    import math
    
    def distance(p1, p2):
        return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)
    
    def brute_force(points):
        min_dist = float('inf')
        n = len(points)
        for i in range(n):
            for j in range(i+1, n):
                min_dist = min(min_dist, distance(points[i], points[j]))
        return min_dist
    
    def strip_closest(strip, d):
        min_dist = d
        strip.sort(key=lambda p: p[1])
        
        for i in range(len(strip)):
            j = i + 1
            while j < len(strip) and (strip[j][1] - strip[i][1]) < min_dist:
                min_dist = min(min_dist, distance(strip[i], strip[j]))
                j += 1
        
        return min_dist
    
    def closest_util(px, py):
        n = len(px)
        
        if n <= 3:
            return brute_force(px)
        
        mid = n // 2
        midpoint = px[mid]
        
        pyl = [p for p in py if p[0] <= midpoint[0]]
        pyr = [p for p in py if p[0] > midpoint[0]]
        
        dl = closest_util(px[:mid], pyl)
        dr = closest_util(px[mid:], pyr)
        
        d = min(dl, dr)
        
        strip = [p for p in py if abs(p[0] - midpoint[0]) < d]
        
        return min(d, strip_closest(strip, d))
    
    px = sorted(points, key=lambda p: p[0])
    py = sorted(points, key=lambda p: p[1])
    
    return closest_util(px, py)


def max_subarray_divide_conquer(arr):
    """
    Maximum Subarray Sum using Divide and Conquer
    Time: O(n log n)
    """
    def max_crossing_sum(arr, left, mid, right):
        left_sum = float('-inf')
        sum_val = 0
        for i in range(mid, left-1, -1):
            sum_val += arr[i]
            left_sum = max(left_sum, sum_val)
        
        right_sum = float('-inf')
        sum_val = 0
        for i in range(mid+1, right+1):
            sum_val += arr[i]
            right_sum = max(right_sum, sum_val)
        
        return left_sum + right_sum
    
    def max_subarray_util(arr, left, right):
        if left == right:
            return arr[left]
        
        mid = (left + right) // 2
        
        left_max = max_subarray_util(arr, left, mid)
        right_max = max_subarray_util(arr, mid+1, right)
        cross_max = max_crossing_sum(arr, left, mid, right)
        
        return max(left_max, right_max, cross_max)
    
    return max_subarray_util(arr, 0, len(arr)-1)


def strassen_matrix_multiply(A, B):
    """
    Strassen's Matrix Multiplication
    Time: O(n^2.807)
    
    Note: Only works for square matrices with size power of 2
    """
    n = len(A)
    
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    
    # Split matrices
    mid = n // 2
    A11 = [row[:mid] for row in A[:mid]]
    A12 = [row[mid:] for row in A[:mid]]
    A21 = [row[:mid] for row in A[mid:]]
    A22 = [row[mid:] for row in A[mid:]]
    
    B11 = [row[:mid] for row in B[:mid]]
    B12 = [row[mid:] for row in B[:mid]]
    B21 = [row[:mid] for row in B[mid:]]
    B22 = [row[mid:] for row in B[mid:]]
    
    # Helper functions
    def add(X, Y):
        return [[X[i][j] + Y[i][j] for j in range(len(X[0]))] for i in range(len(X))]
    
    def subtract(X, Y):
        return [[X[i][j] - Y[i][j] for j in range(len(X[0]))] for i in range(len(X))]
    
    # Strassen's 7 products
    M1 = strassen_matrix_multiply(add(A11, A22), add(B11, B22))
    M2 = strassen_matrix_multiply(add(A21, A22), B11)
    M3 = strassen_matrix_multiply(A11, subtract(B12, B22))
    M4 = strassen_matrix_multiply(A22, subtract(B21, B11))
    M5 = strassen_matrix_multiply(add(A11, A12), B22)
    M6 = strassen_matrix_multiply(subtract(A21, A11), add(B11, B12))
    M7 = strassen_matrix_multiply(subtract(A12, A22), add(B21, B22))
    
    # Combine
    C11 = add(subtract(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(subtract(add(M1, M3), M2), M6)
    
    # Construct result
    result = []
    for i in range(mid):
        result.append(C11[i] + C12[i])
    for i in range(mid):
        result.append(C21[i] + C22[i])
    
    return result


def binary_search_recursive(arr, target, left=0, right=None):
    """
    Binary Search (Recursive)
    Time: O(log n)
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


# Example usage
if __name__ == "__main__":
    print("Merge Sort:", merge_sort([64, 34, 25, 12, 22, 11, 90]))
    print("Quick Sort:", quick_sort([64, 34, 25, 12, 22, 11, 90]))
    print("Quick Select (3rd smallest):", quick_select([7, 10, 4, 3, 20, 15], 2))
    print("Count Inversions:", count_inversions([2, 4, 1, 3, 5]))
    print("Max Subarray:", max_subarray_divide_conquer([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    
    points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    print("Closest Pair Distance:", closest_pair_points(points))
