def factorial(n):
    """
    Calculate the factorial of n using recursion.
    n! = n * (n-1) * (n-2) * ... * 1
    Base case: 0! = 1
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    """
    Calculate the nth Fibonacci number using recursion.
    F(n) = F(n-1) + F(n-2)
    Base cases: F(0) = 0, F(1) = 1
    Note: This is O(2^n) without memoization!
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

if __name__ == "__main__":
    print(f"Factorial of 5: {factorial(5)}")  # Should be 120
    print(f"Fibonacci(6): {fibonacci(6)}")    # Should be 8 (0, 1, 1, 2, 3, 5, 8)
