# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow = fast = head
        #1) we get the middle
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        #2) reverse the second linked list
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        # 3) we merge two listed

        first = head
        second = prev
        while first and second: # head is the first linked list
            nxt1 = first.next
            nxt2 = second.next

            first.next = second
            second.next = nxt1

            second = nxt2
            first = nxt1