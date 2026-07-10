# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if n==1 and head.next==None:
            return None
        current = head
        count = 0
        while count<n:
            current = current.next
            count += 1
        if current==None:
            return head.next
        prev = head
        if current:
            while current.next:
                current = current.next
                prev = prev.next
        prev.next = prev.next.next

        return head