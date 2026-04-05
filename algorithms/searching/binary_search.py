def binary_search_iterative(arr, target):
    """
    Find target in a sorted array using an iterative approach.
    Returns the index if found, else -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def binary_search_recursive(arr, target, low, high):
    """
    Find target in a sorted array using a recursive approach.
    Returns the index if found, else -1.
    """
    if low > high:
        return -1

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)

if __name__ == "__main__":
    sorted_list = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    target = 70
    
    print(f"Iterative Search for {target}: Index {binary_search_iterative(sorted_list, target)}")
    print(f"Recursive Search for {target}: Index {binary_search_recursive(sorted_list, target, 0, len(sorted_list) - 1)}")
