class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        node = Node(val)
        if not self.root:
            self.root = node
            return

        current = self.root

        while current:
            if node.val == current.val:
                return
            elif node.val > current.val:
                if not current.right:
                    current.right = node
                    return
                else:
                    current = current.right
            elif node.val < current.val:
                if not current.left:
                    current.left = node
                    return
                else:
                    current = current.left

    def print_leaves(self, node, result):
        if not node:
            return
        if node.left is None and node.right is None:
            result.append(node.val)
        if node.left:
            self.print_leaves(node.left, result)
        if node.right:
            self.print_leaves(node.right, result)
        return result


binary_tree = BinaryTree()
binary_tree.insert(100)
binary_tree.insert(80)
binary_tree.insert(200)

leaves = binary_tree.print_leaves(binary_tree.root, [])
leaves_string = ", ".join(str(leaf) for leaf in leaves)
print(leaves_string)
