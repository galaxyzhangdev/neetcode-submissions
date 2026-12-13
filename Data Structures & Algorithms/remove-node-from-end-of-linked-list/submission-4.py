# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #  fake node before head
        # so remove left.next otherwise can't remove left
        dummy = ListNode(0, head)
        l = dummy
        r = head

        # 1. move right n steps ahead
        while n > 0:
            r = r.next
            n -= 1
        
        # 2. move both until right falls off the end
        while r:
            l = l.next
            r = r.next

        # 3. skip the target: left.next
        l.next = l.next.next
        return dummy.next
