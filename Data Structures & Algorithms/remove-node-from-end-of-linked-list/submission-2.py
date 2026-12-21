# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        counter = 0 
        dummy = head
        

     

        while dummy:
            dummy = dummy.next
            counter += 1

        index = counter - n
        print(index)
    

        dummy1 = head
        
        cur, prev = dummy1, None
        for i in range(index):
            prev = cur 
            cur = cur.next

        if index == 0:
            return head.next

        if prev is None:
            return None

        prev.next = cur.next 

        return dummy1

        