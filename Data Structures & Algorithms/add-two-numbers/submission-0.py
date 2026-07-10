# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1==None and l2==None:
            return ListNode()
        l1_num = 0
        if l1:
            cur = l1
            count = 0
            while cur:
                l1_num += cur.val*(10**count)
                count += 1
                cur = cur.next
            
        l2_num = 0
        if l2:
            cur = l2
            count = 0
            while cur:
                l2_num += cur.val*(10**count)
                count += 1
                cur = cur.next
        
        l_num = str(l1_num + l2_num)
        l = ListNode()
        cur = l
        for i in range(len(l_num)-1,-1,-1):
            if i == len(l_num)-1:
                cur.val = int(l_num[i])
            else:
                temp = ListNode(int(l_num[i]))
                cur.next = temp
                cur = cur.next
        return l
