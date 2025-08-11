from collections import deque
from typing import Optional, List

from binary_search_tree import binary_search_tree


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    @staticmethod
    def level_order_traversal(root: Optional[TreeNode]) -> List[List[int]]:
        results = []
        queue = deque()
        queue.append(root)

        while queue:
            queue_length = len(queue)
            level = []

            for i in range(queue_length):
                node = queue.popleft()
                if node:
                    level.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)

            if len(level) > 0:
                results.append(level)

        return results


binary_search_tree.insert(1)
binary_search_tree.insert(2)
binary_search_tree.insert(3)
binary_search_tree.insert(4)
binary_search_tree.insert(5)

print(Solution.level_order_traversal(binary_search_tree.root))
