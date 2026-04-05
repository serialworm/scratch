from dsa_python.algorithms.recursion.recursion_basics import factorial, fibonacci
from dsa_python.algorithms.recursion.tower_of_hanoi import tower_of_hanoi

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800

def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(6) == 8
    assert fibonacci(10) == 55

def test_tower_of_hanoi():
    # 2^n - 1 moves required for n disks
    n = 3
    moves = []
    tower_of_hanoi(n, 'A', 'C', 'B', moves)
    assert len(moves) == (2**n) - 1
    
    # Check simple move for 1 disk
    n = 1
    moves = []
    tower_of_hanoi(n, 'A', 'C', 'B', moves)
    assert len(moves) == 1
    assert moves[0] == "Move disk 1 from A to C"

if __name__ == "__main__":
    test_factorial()
    test_fibonacci()
    test_tower_of_hanoi()
    print("Recursion tests passed!")
