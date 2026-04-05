from dsa_python.algorithms.sorting.merge_sort import merge_sort
from dsa_python.algorithms.sorting.quick_sort import quick_sort

def test_merge_sort():
    # Regular unsorted list
    arr = [38, 27, 43, 3, 9, 82, 10]
    assert merge_sort(arr) == sorted(arr)
    
    # Already sorted
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    # Reverse sorted
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
    # Empty list
    assert merge_sort([]) == []
    
    # Single element
    assert merge_sort([42]) == [42]
    
    # List with duplicates
    assert merge_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == sorted([3, 1, 4, 1, 5, 9, 2, 6, 5])

def test_quick_sort():
    # Regular unsorted list
    arr = [10, 7, 8, 9, 1, 5]
    assert quick_sort(arr.copy()) == sorted(arr)
    
    # Already sorted
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    # Reverse sorted
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
    # Empty list
    assert quick_sort([]) == []
    
    # Single element
    assert quick_sort([42]) == [42]
    
    # List with duplicates
    assert quick_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == sorted([3, 1, 4, 1, 5, 9, 2, 6, 5])

if __name__ == "__main__":
    test_merge_sort()
    test_quick_sort()
    print("Sorting tests passed!")
