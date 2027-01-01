# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # find the index from the end using
        run = head 
        length = 0
        while run is not None:
            length += 1
            run = run.next


        counter = length - n 
        prev = None
        cur = head

        if counter == 0:
            return head.next

        # locate node 
        # Make previous pointer point to next pointer 
        while counter > 0:

            prev = cur 
            cur = cur.next
            counter -= 1 

        nxt = cur.next 
        cur.next = None
        prev.next = nxt 

        

        return head

