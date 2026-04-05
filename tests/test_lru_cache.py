from dsa_python.data_structures.lru_cache.lru_cache import LRUCache

def test_lru_cache():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    
    # After access to 1, 2 is the least recently used
    cache.put(3, 3) # evicts 2
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    
    # After access to 3, 1 is the least recently used
    cache.put(4, 4) # evicts 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    
    # Update existing value
    cache.put(4, 40)
    assert cache.get(4) == 40

if __name__ == "__main__":
    test_lru_cache()
    print("LRU Cache tests passed!")
