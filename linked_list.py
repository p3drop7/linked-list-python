class LinkedList:
    class Node:
        def __init__(self, element):
            self.element = element
            self.next = None
            
    def __init__(self):
        self.length = 0
        self.head = None

    def is_empty(self):
        return self.length == 0
    
    def add(self, element):
        node = self.Node(element)
        if self.is_empty():
            self.head = node
        else:
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node
        self.length += 1

    def remove(self, element):
        previous_node = None
        current_node = self.head
        while current_node is not None and current_node.element != element:
            previous_node = current_node
            current_node = current_node.next
        if current_node is None:
            return        
        elif previous_node is not None:
            previous_node.next = current_node.next
        else:
            self.head = current_node.next
        self.length -= 1

    def __str__(self):
        list_string = "-"
        current_node = None
        if self.head is not None:
            current_node = self.head
        if self.head is None:
            return
        
        while current_node is not None:
            if current_node.next is None:
                list_string += f"({current_node.element},-)"
            else:
                list_string += f"({current_node.element},{current_node.next.element})"
            current_node = current_node.next
        list_string += "-"
        return list_string

my_list = LinkedList()
print(my_list.is_empty())

my_list.add(1)
my_list.add(2)
my_list.add(3)
my_list.add(4)
my_list.add(5)
my_list.add(6)
print(my_list.is_empty())
print(my_list.length)
my_list.remove(1)
print(my_list.length)
print(my_list)