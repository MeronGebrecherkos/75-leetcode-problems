class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
    
        previous = None
        current = head

        while current:
            nextNode = current.next
            current.next = previous
            previous = current
            current = nextNode

        return previous    
