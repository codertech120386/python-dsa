class Solution:
    @staticmethod
    def max_depth(self, root):
        if not root:
            return 0

        return 1 + max(Solution.max_depth(root.left), Solution.max_depth(root.right))
