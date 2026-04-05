from dsa_python.data_structures.heaps.min_heap import MinHeap

def test_min_heap():
    mh = MinHeap()
    values = [20, 15, 30, 5, 10]
    for v in values:
        mh.insert(v)
    
    # After inserting [20, 15, 30, 5, 10], 5 should be at root
    assert mh.peek() == 5
    assert mh.size() == 5
    
    # Extract min should always give smallest
    assert mh.extract_min() == 5
    assert mh.peek() == 10
    
    assert mh.extract_min() == 10
    assert mh.extract_min() == 15
    assert mh.extract_min() == 20
    assert mh.extract_min() == 30
    assert mh.extract_min() is None
    assert mh.size() == 0

if __name__ == "__main__":
    test_min_heap()
    print("Heap tests passed!")
