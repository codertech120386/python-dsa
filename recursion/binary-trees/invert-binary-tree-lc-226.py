from typing import Optional

from binary_search_tree import binary_search_tree


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invert_binary_tree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        temp = root.left
        root.left = root.right
        root.right = temp

        self.invert_binary_tree(root.left)
        self.invert_binary_tree(root.right)

        return root


binary_search_tree.insert(4)
binary_search_tree.insert(2)
binary_search_tree.insert(7)
binary_search_tree.insert(1)
binary_search_tree.insert(3)
binary_search_tree.insert(6)
binary_search_tree.insert(9)

solution = Solution()

print(solution.invert_binary_tree(binary_search_tree.root))
