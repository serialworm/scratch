class Node:
    """A node in a singly linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    """A basic singly linked list implementation."""
    def __init__(self):
        self.head = None

    def append(self, data):
        """Add a new node with the given data to the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def search(self, target):
        """Search for a value in the list and return True if found."""
        current = self.head
        while current:
            if current.data == target:
                return True
            current = current.next
        return False

    def delete(self, target):
        """Remove the first occurrence of target from the list. Return True if deleted."""
        if not self.head:
            return False

        if self.head.data == target:
            self.head = self.head.next
            return True

        current = self.head
        while current.next:
            if current.next.data == target:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def reverse(self):
        """Reverse the linked list in-place. O(n) time, O(1) space."""
        prev = None
        current = self.head
        while current:
            next_node = current.next  # Store next node
            current.next = prev       # Reverse the link
            prev = current             # Move prev to current
            current = next_node       # Move current to next
        self.head = prev

    def display(self):
        """Return a string representation of the list."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) + " -> None"

if __name__ == "__main__":
    # Quick manual test
    ll = SinglyLinkedList()
    ll.append(10)
    ll.append(20)
    ll.append(30)
    print(f"List: {ll.display()}")
    
    print("Reversing list...")
    ll.reverse()
    print(f"Reversed: {ll.display()}")
    
    print("Searching for 20: {ll.search(20)}")
    
    print("Deleting 20...")
    ll.delete(20)
    print(f"List after deleting 20: {ll.display()}")
    
    print("Deleting 30 (new head)...")
    ll.delete(30)
    print(f"List after deleting 30: {ll.display()}")
