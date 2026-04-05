def fibonacci_memoization(n, memo=None):
    """
    Calculate the nth Fibonacci number using Top-Down DP (Memoization).
    Time Complexity: O(n)
    Space Complexity: O(n) for memo and recursion stack.
    """
    if memo is None:
        memo = {}
    
    # Base cases
    if n <= 1:
        return n
    
    # Check if we've already calculated this
    if n in memo:
        return memo[n]
    
    # Calculate and store in memo
    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]

def fibonacci_tabulation(n):
    """
    Calculate the nth Fibonacci number using Bottom-Up DP (Tabulation).
    Time Complexity: O(n)
    Space Complexity: O(n) for the table.
    """
    if n <= 1:
        return n
    
    # Create a table to store results
    table = [0] * (n + 1)
    table[1] = 1
    
    # Build the table from the bottom up
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
    
    return table[n]

def fibonacci_optimized(n):
    """
    Space-optimized version of tabulation.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1

if __name__ == "__main__":
    n = 50
    print(f"Fibonacci({n}) using Memoization: {fibonacci_memoization(n)}")
    print(f"Fibonacci({n}) using Tabulation: {fibonacci_tabulation(n)}")
    print(f"Fibonacci({n}) Space-Optimized: {fibonacci_optimized(n)}")
