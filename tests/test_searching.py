from dsa_python.algorithms.searching.binary_search import binary_search_iterative, binary_search_recursive

def test_binary_search():
    arr = [2, 4, 6, 8, 10, 12, 14, 16]
    
    # Test iterative
    assert binary_search_iterative(arr, 10) == 4
    assert binary_search_iterative(arr, 2) == 0
    assert binary_search_iterative(arr, 16) == 7
    assert binary_search_iterative(arr, 5) == -1

    # Test recursive
    high = len(arr) - 1
    assert binary_search_recursive(arr, 10, 0, high) == 4
    assert binary_search_recursive(arr, 2, 0, high) == 0
    assert binary_search_recursive(arr, 16, 0, high) == 7
    assert binary_search_recursive(arr, 5, 0, high) == -1

if __name__ == "__main__":
    test_binary_search()
    print("Searching tests passed!")
