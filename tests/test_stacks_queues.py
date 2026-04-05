from dsa_python.data_structures.stacks_queues.stack import Stack
from dsa_python.data_structures.stacks_queues.queue import Queue

def test_stack():
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.pop() == 20
    assert s.peek() == 10
    assert s.size() == 1
    assert s.is_empty() == False
    s.pop()
    assert s.is_empty() == True

def test_queue():
    q = Queue()
    q.enqueue("a")
    q.enqueue("b")
    assert q.dequeue() == "a"
    assert q.front() == "b"
    assert q.size() == 1
    assert q.is_empty() == False
    q.dequeue()
    assert q.is_empty() == True

if __name__ == "__main__":
    test_stack()
    test_queue()
    print("Stack and Queue tests passed!")
