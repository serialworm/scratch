def merge_sort(arr):
    """
    Sorts an array using the Merge Sort algorithm.
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return _merge(left_half, right_half)

def _merge(left, right):
    """Helper function to merge two sorted arrays."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

if __name__ == "__main__":
    unsorted = [38, 27, 43, 3, 9, 82, 10]
    print(f"Unsorted: {unsorted}")
    sorted_arr = merge_sort(unsorted)
    print(f"Sorted:   {sorted_arr}")
