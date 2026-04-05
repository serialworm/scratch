class MinHeap:
    """
    A Min-Heap implementation using an array.
    Property: Parent is always smaller than or equal to its children.
    """
    def __init__(self):
        self.heap = []

    def insert(self, val):
        """Insert a value into the heap. O(log n)"""
        self.heap.append(val)
        self._bubble_up(len(self.heap) - 1)

    def extract_min(self):
        """Remove and return the minimum element. O(log n)"""
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        min_val = self.heap[0]
        # Move the last element to the root and bubble it down
        self.heap[0] = self.heap.pop()
        self._bubble_down(0)
        return min_val

    def peek(self):
        """Return the minimum element without removing it. O(1)"""
        return self.heap[0] if self.heap else None

    def size(self):
        return len(self.heap)

    def _bubble_up(self, index):
        """Move an element up to its correct position."""
        parent_idx = (index - 1) // 2
        if index > 0 and self.heap[index] < self.heap[parent_idx]:
            # Swap with parent
            self.heap[index], self.heap[parent_idx] = self.heap[parent_idx], self.heap[index]
            self._bubble_up(parent_idx)

    def _bubble_down(self, index):
        """Move an element down to its correct position."""
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            # Swap with the smaller child
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._bubble_down(smallest)

if __name__ == "__main__":
    mh = MinHeap()
    for v in [10, 5, 15, 2, 8]:
        mh.insert(v)
        print(f"Inserted {v}, Current Heap: {mh.heap}")
    
    print(f"Extracted Min: {mh.extract_min()}")
    print(f"Heap after extraction: {mh.heap}")
