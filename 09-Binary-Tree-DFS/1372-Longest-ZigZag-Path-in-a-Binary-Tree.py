class Solution:
    def longestZigZag(self, root):
        self.maximum = 0

        def dfs(node, left, right):
            if not node:
                return

            self.maximum = max(self.maximum, left, right)

            dfs(node.left, right + 1, 0)
            dfs(node.right, 0, left + 1)

        dfs(root, 0, 0)

        return self.maximum
        
