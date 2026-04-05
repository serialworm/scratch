from dsa_python.data_structures.linked_lists.singly_linked_list import SinglyLinkedList

def test_append():
    ll = SinglyLinkedList()
    ll.append(10)
    ll.append(20)
    assert ll.display() == "10 -> 20 -> None"

def test_search():
    ll = SinglyLinkedList()
    ll.append(10)
    ll.append(20)
    assert ll.search(10) == True
    assert ll.search(30) == False

def test_delete():
    ll = SinglyLinkedList()
    ll.append(10)
    ll.append(20)
    ll.append(30)
    
    # Delete middle
    assert ll.delete(20) == True
    assert ll.display() == "10 -> 30 -> None"
    
    # Delete head
    assert ll.delete(10) == True
    assert ll.display() == "30 -> None"
    
    # Delete remaining
    assert ll.delete(30) == True
    assert ll.display() == " -> None"
    
    # Delete non-existent
    assert ll.delete(40) == False

def test_reverse():
    ll = SinglyLinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.reverse()
    assert ll.display() == "3 -> 2 -> 1 -> None"
    
    # Reverse empty list
    empty_ll = SinglyLinkedList()
    empty_ll.reverse()
    assert empty_ll.display() == " -> None"
    
    # Reverse single element list
    single_ll = SinglyLinkedList()
    single_ll.append(100)
    single_ll.reverse()
    assert single_ll.display() == "100 -> None"

if __name__ == "__main__":
    # Running basic assertions if pytest isn't used
    test_append()
    test_search()
    test_delete()
    test_reverse()
    print("All tests passed!")
