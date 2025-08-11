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
    def binary_tree_right_side_view(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        queue = deque([root])

        while queue:
            right_side = None
            queue_length = len(queue)

            for i in range(queue_length):
                node = queue.popleft()

                if node:
                    right_side = node
                    queue.append(node.left)
                    queue.append(node.right)

                if right_side:
                    result.append(right_side.val)
        return result


binary_search_tree.insert(1)
binary_search_tree.insert(2)
binary_search_tree.insert(3)
binary_search_tree.insert(5)
binary_search_tree.insert(4)

solution = Solution()

print(solution.binary_tree_right_side_view(binary_search_tree.root))
