class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        node = Node(val)
        if self.root is None:
            self.root = node
            return

        current = self.root
        while current:
            if node.val <= current.val:
                if current.left is None:
                    current.left = node
                    break
                else:
                    current = current.left
            elif node.val > current.val:
                if current.right is None:
                    current.right = node
                    break
                else:
                    current = current.right

    def search(self, val):
        if not self.root:
            return False

        current = self.root

        while True:
            if val == current.val:
                return current
            elif val < current:
                if current.left is None:
                    return False
                else:
                    current = current.left
            elif val > current:
                if current.right is None:
                    return False
                else:
                    current = current.right

    def inorder_traversal(self, node):
        if node is None:
            return

        self.inorder_traversal(node.left)
        print(node.val)
        self.inorder_traversal(node.right)


binary_search_tree = BinarySearchTree()
# binary_search_tree.insert(50)
# binary_search_tree.insert(30)
# binary_search_tree.insert(20)
# binary_search_tree.insert(40)
# binary_search_tree.insert(70)
# binary_search_tree.insert(60)
# binary_search_tree.insert(80)
#
# print(binary_search_tree.inorder_traversal(binary_search_tree.root))
