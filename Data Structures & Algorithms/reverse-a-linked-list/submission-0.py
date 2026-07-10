# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        while current:
            if current == head:
                current_prev = current.next
                current.next = None
            else:
                current_prev = current.next
                current.next = current_next
            current_next = current
            if current_prev:
                current = current_prev
            else:
                return current_next