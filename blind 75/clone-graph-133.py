from typing import Optional


class Node:
    def __init__(self, node, neighbours):
        self.node = node
        self.neighbours = neighbours


class Solution:
    @staticmethod
    def clone_graph(node: Optional["Node"]) -> Optional["Node"]:
        pass


# n = [2, 3, 1, 1, 4]
n = [[2, 4], [1, 3], [2, 4], [1, 3]]
print(Solution.clone_graph(n))
