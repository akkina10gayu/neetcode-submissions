# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = list1
        head2 = list2

        if head1==None and head2==None:
            return None
        if not head1:
            return head2
        if not head2:
            return head1
        if head1.val<=head2.val:
            head = head1
            head1 = head1.next
        else:
            head = head2
            head2 = head2.next
        cur = head
        cur.next = None
        while head1 or head2:
            if not head1:
                cur.next = head2
                break
            if not head2:
                cur.next = head1
                break
            if head1.val<=head2.val:
                cur.next = head1
                cur = cur.next
                head1 = head1.next
                cur.next = None
            else:
                cur.next = head2
                cur = cur.next
                head2 = head2.next
                cur.next = None
        return head