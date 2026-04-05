class Node:
    """A node in a doubly linked list."""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    """
    A Least Recently Used (LRU) Cache.
    Combines a Doubly Linked List for access order and a Hash Map for O(1) lookups.
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key -> Node
        
        # Dummy head and tail nodes to simplify edge cases
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key):
        """Return the value of the key if it exists, otherwise -1. O(1)"""
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._add(node)  # Move to the front (most recent)
            return node.value
        return -1

    def put(self, key, value):
        """Add or update the value of the key. O(1)"""
        if key in self.cache:
            self._remove(self.cache[key])
        
        new_node = Node(key, value)
        self._add(new_node)
        self.cache[key] = new_node
        
        if len(self.cache) > self.capacity:
            # Evict the least recently used (node before tail)
            lru_node = self.tail.prev
            self._remove(lru_node)
            del self.cache[lru_node.key]

    def _remove(self, node):
        """Internal helper to remove a node from the doubly linked list."""
        p = node.prev
        n = node.next
        p.next = n
        n.prev = p

    def _add(self, node):
        """Internal helper to add a node right after the head (most recent)."""
        n = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = n
        n.prev = node

if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    print(f"Get 1: {cache.get(1)}")       # returns 1
    cache.put(3, 3)                      # evicts key 2
    print(f"Get 2 (evicted): {cache.get(2)}") # returns -1
    cache.put(4, 4)                      # evicts key 1
    print(f"Get 1 (evicted): {cache.get(1)}") # returns -1
    print(f"Get 3: {cache.get(3)}")       # returns 3
    print(f"Get 4: {cache.get(4)}")       # returns 4
