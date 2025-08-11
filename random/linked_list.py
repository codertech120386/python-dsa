class LinkedList:
    def __init__(self):
        self.head, self.tail = None, None

    def insert(self, node):
        if not self.head:
            self.head, self.tail = node, node
        else:
            self.tail = node
            node.next = self.tail
