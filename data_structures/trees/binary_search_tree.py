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

    def delete(self, key):
        """Remove a key from the BST."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, current, key):
        """Helper to recursively delete a key and return the new root of the subtree."""
        if current is None:
            return current

        if key < current.key:
            current.left = self._delete_recursive(current.left, key)
        elif key > current.key:
            current.right = self._delete_recursive(current.right, key)
        else:
            # Found the node to delete!
            
            # Case 1 & 2: No child or only one child
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left
            
            # Case 3: Two children
            # Find the in-order successor (smallest in the right subtree)
            successor = self._min_value_node(current.right)
            current.key = successor.key
            # Delete the successor node
            current.right = self._delete_recursive(current.right, successor.key)
        
        return current

    def _min_value_node(self, node):
        """Helper to find the node with the minimum value in a given subtree."""
        current = node
        while current.left is not None:
            current = current.left
        return current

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
    
    print(f"Initial: {bst.inorder_traversal()}")
    
    print("Deleting 20 (Leaf)...")
    bst.delete(20)
    print(f"After 20: {bst.inorder_traversal()}")
    
    print("Deleting 30 (One child)...")
    bst.delete(30)
    print(f"After 30: {bst.inorder_traversal()}")
    
    print("Deleting 50 (Root/Two children)...")
    bst.delete(50)
    print(f"After 50: {bst.inorder_traversal()}")
