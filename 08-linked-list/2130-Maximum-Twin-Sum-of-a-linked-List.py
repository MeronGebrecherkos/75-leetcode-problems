class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        values = []

        while head:
            values.append(head.val)
            head = head.next

        maximum = 0
        n = len(values)

        for i in range(n // 2):
            total = values[i] + values[n - 1 - i]
            maximum = max(maximum, total)

        return maximum
        
