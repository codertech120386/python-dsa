from typing import Optional

from binary_search_tree import binary_search_tree


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def is_valid_binary_search_tree(self, root: Optional[TreeNode]) -> bool:
        def valid(node, left, right):
            if not node:
                return True
            if not node.value < right and node.value > left:
                return False
            return valid(node.left, left, node.value) and valid(node.right, node.value, right)

        return valid(root, float("-inf"), float("inf"))


binary_search_tree.insert(1)
binary_search_tree.insert(1)

solution = Solution()

print(solution.is_valid_binary_search_tree(binary_search_tree.root))
