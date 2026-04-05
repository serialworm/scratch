def quick_sort(arr, low=0, high=None):
    """
    Sorts an array using the Quick Sort algorithm (in-place).
    Time Complexity: O(n log n) average, O(n^2) worst case.
    Space Complexity: O(log n) for recursion stack.
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # partition_index is the index where the pivot is now in its correct place
        partition_index = _partition(arr, low, high)

        # Recursively sort elements before and after partition
        quick_sort(arr, low, partition_index - 1)
        quick_sort(arr, partition_index + 1, high)
    
    return arr

def _partition(arr, low, high):
    """
    Helper function that takes the last element as pivot, places
    the pivot element at its correct position in sorted array, and 
    places all smaller elements to the left and larger to the right.
    """
    pivot = arr[high]
    i = low - 1  # Index of smaller element

    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Place the pivot in its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

if __name__ == "__main__":
    unsorted = [10, 7, 8, 9, 1, 5]
    print(f"Unsorted: {unsorted}")
    sorted_arr = quick_sort(unsorted.copy()) # Use .copy() to keep original for display
    print(f"Sorted:   {sorted_arr}")
