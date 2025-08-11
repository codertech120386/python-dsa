class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        node = Node(val)
        if not self.head:
            self.head = node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = node

    def print_nodes(self):
        curr = self.head

        while curr:
            print(curr.val)
            curr = curr.next

    def reverse_list(self, node):
        if not node or not node.next:
            self.head = node
            return node

        p = self.reverse_list(node.next)
        node.next.next = node
        node.next = None
        return p

# linked_list = LinkedList()
# linked_list.append(1)
# linked_list.append(2)
# linked_list.append(3)
# linked_list.append(4)
# linked_list.append(5)
#
# linked_list.print_nodes()
#
# linked_list.reverse_list(linked_list.head)
#
# linked_list.print_nodes()
