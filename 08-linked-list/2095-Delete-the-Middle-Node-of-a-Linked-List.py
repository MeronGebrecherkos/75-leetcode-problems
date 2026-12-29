class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if not head.next:
            return None

        n = 0
        temp = head

        while temp:
            n += 1
            temp = temp.next

        temp = head

        for i in range(n // 2 - 1):
            temp = temp.next

        temp.next = temp.next.next

        return head  
