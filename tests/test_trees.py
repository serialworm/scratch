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

def test_bst_deletion():
    bst = BinarySearchTree()
    # Structure:
    #      50
    #    /    \
    #   30     70
    #  /  \    /  \
    # 20  40  60  80
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)
    
    # Case 1: Delete Leaf
    bst.delete(20)
    assert bst.inorder_traversal() == [30, 40, 50, 60, 70, 80]
    
    # Case 2: Delete Node with One Child
    # (After deleting 20, 30 has only one child: 40)
    bst.delete(30)
    assert bst.inorder_traversal() == [40, 50, 60, 70, 80]
    
    # Case 3: Delete Node with Two Children (The Root)
    bst.delete(50)
    assert bst.inorder_traversal() == [40, 60, 70, 80]
    
    # Final check
    assert bst.search(50) is None
    assert bst.search(70) is not None

if __name__ == "__main__":
    test_bst_operations()
    test_bst_deletion()
    print("Tree tests passed!")
