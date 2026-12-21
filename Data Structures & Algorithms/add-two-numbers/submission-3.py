# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        

        dummy = ListNode()
        cur = dummy 
        
        carry = 0

        while l1 or l2:
            
            if l1 is None:
                val1 = 0
            else:  
                val1 = l1.val
            
            if l2 is None:
                val2 = 0
            else:
                val2 = l2.val
            
            value = val1 + val2 + carry
            carry = 0

            if value >= 10:
                carry = value // 10
                value = value % 10
                cur.next = ListNode(value)
            else:
                cur.next = ListNode(value)
            
            
            cur = cur.next
            if l1: 
                l1= l1.next 
            if l2:
                l2 = l2.next
        
        if carry != 0:
            cur.next = ListNode(carry)
        
        return dummy.next
                



        