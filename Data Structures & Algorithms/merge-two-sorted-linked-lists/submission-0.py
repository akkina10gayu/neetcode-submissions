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

        if head1==None:
            return head2
        if head2==None:
            return head1

        if head1.val <= head2.val:
            head = head1
            head1 = head1.next
        else:
            head = head2
            head2 = head2.next
        head.next = None
        current = head
        while head1:
            if head2:
                if head1.val<=head2.val:
                    temp = head1.next
                    current.next = head1
                    head1 = temp
                    current = current.next
                    current.next = None
                    
                else:
                    temp = head2.next
                    current.next = head2
                    head2 = temp
                    current = current.next
                    current.next = None
            else:
                break
                
        while head1:
            temp = head1.next
            current.next = head1
            head1 = temp
            current = current.next
            current.next = None

        while head2:
            temp = head2.next
            current.next = head2
            head2 = temp
            current = current.next
            current.next = None

        
        return head