class Node:
    """A node in a Binary Search Tree."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """A basic implementation of a Binary Search Tree (BST)."""
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Insert a key into the BST."""
        if not self.root:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, current, key):
        """Helper to recursively insert a key."""
        if key < current.key:
            if current.left is None:
                current.left = Node(key)
            else:
                self._insert_recursive(current.left, key)
        elif key > current.key:
            if current.right is None:
                current.right = Node(key)
            else:
                self._insert_recursive(current.right, key)
        # Duplicate keys are typically ignored in a basic BST

    def search(self, key):
        """Search for a key in the BST and return the Node if found."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, current, key):
        """Helper to recursively search for a key."""
        if current is None or current.key == key:
            return current
        
        if key < current.key:
            return self._search_recursive(current.left, key)
        return self._search_recursive(current.right, key)

    def inorder_traversal(self):
        """Perform an in-order traversal and return a list of keys (sorted)."""
        elements = []
        self._inorder_recursive(self.root, elements)
        return elements

    def _inorder_recursive(self, current, elements):
        """Helper to recursively perform in-order traversal."""
        if current:
            self._inorder_recursive(current.left, elements)
            elements.append(current.key)
            self._inorder_recursive(current.right, elements)

if __name__ == "__main__":
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)
    
    print(f"In-order Traversal (Sorted): {bst.inorder_traversal()}")
    print(f"Searching for 40: {'Found' if bst.search(40) else 'Not Found'}")
    print(f"Searching for 100: {'Found' if bst.search(100) else 'Not Found'}")
