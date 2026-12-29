class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        queue = [root]
        level = 1
        max_sum = float('-inf')
        result = 1

        while queue:
            size = len(queue)
            current_sum = 0

            for i in range(size):
                node = queue.pop(0)
                current_sum += node.val

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            if current_sum > max_sum:
                max_sum = current_sum
                result = level

            level += 1

        return result
