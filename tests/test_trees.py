from dsa_python.data_structures.trees.binary_search_tree import BinarySearchTree

def test_bst_operations():
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40]
    for v in values:
        bst.insert(v)
    
    # In-order traversal of a BST should always be sorted
    assert bst.inorder_traversal() == sorted(values)
    
    # Test search
    assert bst.search(30) is not None
    assert bst.search(30).key == 30
    assert bst.search(100) is None

if __name__ == "__main__":
    test_bst_operations()
    print("Tree tests passed!")
