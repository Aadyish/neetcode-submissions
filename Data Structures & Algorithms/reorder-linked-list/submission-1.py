# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
       

        # basically even numbers are ascending and odd numbers are descending 
        # make reverse list, then

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next 

        cur = slow.next 
        slow.next = None
        prev = None

        while cur:
            nxt = cur.next
            cur.next = prev 
            prev = cur
            cur = nxt


        first, second = head, prev

        while second: 

            first_nxt, second_nxt = first.next, second.next  
            first.next = second
            second.next = first_nxt
            first = first_nxt 
            second = second_nxt

     



