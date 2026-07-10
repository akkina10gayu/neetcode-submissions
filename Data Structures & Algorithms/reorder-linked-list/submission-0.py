# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next:

            current = head
            prev = current
            next = current.next

            while current: 
                if next:
                    while next.next:
                        prev = next
                        next = next.next
                    prev.next = None
                    temp = current.next
                    current.next = next
                    current = current.next
                    current.next = temp
                    if current.next:
                        current = current.next
                        prev = current
                        next = current.next
                    else:
                        break
                else:
                    break