from collections import deque

class Queue:
    """A FIFO (First-In-First-Out) queue implementation using collections.deque."""
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the first item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def front(self):
        """Return the first item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self.items[0]

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self.items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self.items)

    def __str__(self):
        return f"Queue: {list(self.items)}"

if __name__ == "__main__":
    q = Queue()
    q.enqueue("first")
    q.enqueue("second")
    q.enqueue("third")
    print(q)
    print(f"Dequeued: {q.dequeue()}")
    print(f"Front: {q.front()}")
    print(f"Size: {q.size()}")
