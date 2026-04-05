from dsa_python.algorithms.dynamic_programming.fibonacci_dp import (
    fibonacci_memoization, 
    fibonacci_tabulation, 
    fibonacci_optimized
)

def test_fibonacci_dp():
    test_cases = [0, 1, 6, 10, 20]
    expected = [0, 1, 8, 55, 6765]
    
    for n, res in zip(test_cases, expected):
        assert fibonacci_memoization(n) == res
        assert fibonacci_tabulation(n) == res
        assert fibonacci_optimized(n) == res

if __name__ == "__main__":
    test_fibonacci_dp()
    print("Dynamic Programming tests passed!")
