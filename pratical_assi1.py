class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # 1. Create Linked List (Append at the end)
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # 2. Traverse and print the node values
    def display(self):
        if not self.head:
            print("The linked list is empty.")
            return
            
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    # 3. Insert node at a specific position (1-indexed)
    def insert_at_position(self, position, data):
        if position < 1:
            print("Position must be 1 or greater.")
            return
            
        new_node = Node(data)
        
        # Insert at the head (position 1)
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return
            
        current = self.head
        # Traverse to the node just before the target position
        for _ in range(position - 2):
            if current is None:
                print("Position is out of bounds.")
                return
            current = current.next
            
        if current is None:
            print("Position is out of bounds.")
            return
            
        new_node.next = current.next
        current.next = new_node

    # 4. Delete alternate nodes in the linked list
    def delete_alternate_nodes(self):
        if not self.head:
            return
            
        current = self.head
        while current and current.next:
            # Skip the next node by linking current to the node after next
            current.next = current.next.next
            # Move to the next node to keep
            current = current.next


# --- Example Usage & Testing ---
if __name__ == "__main__":
    ll = SinglyLinkedList()
    
    print("1. Creating Linked List by appending elements (10, 20, 30, 40, 50):")
    for val in [10, 20, 30, 40, 50]:
        ll.append(val)
    ll.display()
    
    print("\n2. Inserting 25 at position 3:")
    ll.insert_at_position(3, 25)
    ll.display()
    
    print("\n3. Deleting alternate nodes:")
    ll.delete_alternate_nodes()
    ll.display()