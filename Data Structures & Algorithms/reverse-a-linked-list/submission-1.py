# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        cur = head
        if cur.next:
            prev = cur.next
        else:
            return head
        next = None
        while cur:
            cur.next = next
            next = cur
            cur = prev
            if cur:
                prev = cur.next
        return next #as the loop ends as cur = None