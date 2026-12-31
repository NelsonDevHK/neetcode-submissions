# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        dummy = cur = ListNode(0,head)
        # 1) we need the find the element we delete
        while cur:
            cur = cur.next
            length += 1
        
        # beaware of outbound in while loop
        # 2) iterrate to that prev position and preform del
        prev = dummy
        count = 0
        while prev.next:
            if count == length - n - 1:
                prev.next = prev.next.next
                return dummy.next
            prev = prev.next
            count += 1
        return dummy.next