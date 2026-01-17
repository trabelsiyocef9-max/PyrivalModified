# pyrival_supplement/backtracking/backtracking.py
"""
Backtracking Algorithms
Common backtracking patterns for competitive programming
"""

def generate_permutations(arr):
    """
    Generate all permutations of array
    Time: O(n! * n)
    """
    result = []
    
    def backtrack(current, remaining):
        if not remaining:
            result.append(current[:])
            return
        
        for i in range(len(remaining)):
            current.append(remaining[i])
            backtrack(current, remaining[:i] + remaining[i+1:])
            current.pop()
    
    backtrack([], arr)
    return result


def generate_combinations(arr, k):
    """
    Generate all combinations of size k
    Time: O(C(n,k) * k)
    """
    result = []
    
    def backtrack(start, current):
        if len(current) == k:
            result.append(current[:])
            return
        
        for i in range(start, len(arr)):
            current.append(arr[i])
            backtrack(i + 1, current)
            current.pop()
    
    backtrack(0, [])
    return result


def generate_subsets(arr):
    """
    Generate all subsets (power set)
    Time: O(2^n * n)
    """
    result = []
    
    def backtrack(start, current):
        result.append(current[:])
        
        for i in range(start, len(arr)):
            current.append(arr[i])
            backtrack(i + 1, current)
            current.pop()
    
    backtrack(0, [])
    return result


def solve_n_queens(n):
    """
    N-Queens Problem
    Time: O(n!)
    """
    result = []
    board = [['.'] * n for _ in range(n)]
    
    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        # Check diagonal
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1
        
        # Check anti-diagonal
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j += 1
        
        return True
    
    def backtrack(row):
        if row == n:
            result.append([''.join(row) for row in board])
            return
        
        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 'Q'
                backtrack(row + 1)
                board[row][col] = '.'
    
    backtrack(0)
    return result


def solve_sudoku(board):
    """
    Sudoku Solver
    Time: O(9^(n*n)) worst case
    
    Args:
        board: 9x9 2D list with 0 for empty cells
    """
    def is_valid(row, col, num):
        # Check row
        if num in board[row]:
            return False
        
        # Check column
        if num in [board[i][col] for i in range(9)]:
            return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if board[i][j] == num:
                    return False
        
        return True
    
    def solve():
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    for num in range(1, 10):
                        if is_valid(i, j, num):
                            board[i][j] = num
                            if solve():
                                return True
                            board[i][j] = 0
                    return False
        return True
    
    solve()
    return board


def word_search(board, word):
    """
    Word Search in 2D grid
    Time: O(m * n * 4^L) where L is word length
    """
    rows, cols = len(board), len(board[0])
    
    def backtrack(r, c, index):
        if index == len(word):
            return True
        
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            board[r][c] != word[index]):
            return False
        
        temp = board[r][c]
        board[r][c] = '#'  # Mark as visited
        
        found = (backtrack(r+1, c, index+1) or
                backtrack(r-1, c, index+1) or
                backtrack(r, c+1, index+1) or
                backtrack(r, c-1, index+1))
        
        board[r][c] = temp  # Restore
        return found
    
    for i in range(rows):
        for j in range(cols):
            if backtrack(i, j, 0):
                return True
    return False


def generate_parentheses(n):
    """
    Generate all valid parentheses combinations
    Time: O(4^n / sqrt(n))
    """
    result = []
    
    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append(current)
            return
        
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    backtrack('', 0, 0)
    return result


def letter_combinations(digits, phone_map=None):
    """
    Letter Combinations of Phone Number
    Time: O(4^n * n)
    """
    if not digits:
        return []
    
    if phone_map is None:
        phone_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
    
    result = []
    
    def backtrack(index, current):
        if index == len(digits):
            result.append(current)
            return
        
        for letter in phone_map[digits[index]]:
            backtrack(index + 1, current + letter)
    
    backtrack(0, '')
    return result


def palindrome_partitioning(s):
    """
    Partition string into all possible palindrome substrings
    Time: O(n * 2^n)
    """
    result = []
    
    def is_palindrome(sub):
        return sub == sub[::-1]
    
    def backtrack(start, current):
        if start == len(s):
            result.append(current[:])
            return
        
        for end in range(start + 1, len(s) + 1):
            substring = s[start:end]
            if is_palindrome(substring):
                current.append(substring)
                backtrack(end, current)
                current.pop()
    
    backtrack(0, [])
    return result


def combination_sum(candidates, target):
    """
    Combination Sum - Find all combinations that sum to target
    Time: O(n^(target/min))
    """
    result = []
    candidates.sort()
    
    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        if remaining < 0:
            return
        
        for i in range(start, len(candidates)):
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])
            current.pop()
    
    backtrack(0, [], target)
    return result


# Example usage
if __name__ == "__main__":
    print("Permutations:", generate_permutations([1, 2, 3]))
    print("Combinations:", generate_combinations([1, 2, 3, 4], 2))
    print("Subsets:", generate_subsets([1, 2, 3]))
    print("N-Queens (4):", len(solve_n_queens(4)), "solutions")
    print("Parentheses (3):", generate_parentheses(3))
    print("Letter Combinations:", letter_combinations("23"))
