"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        map = {} # old node -> new node 
        dummy = head 


        while dummy:
            map[dummy] = Node(dummy.val, None, None)
            dummy = dummy.next
        
        dummy = head

        while dummy:
            if dummy.next:
                map[dummy].next = map[dummy.next]
            if dummy.random:
                map[dummy].random = map[dummy.random]
            dummy = dummy.next

        return map[head] if head else None


        
    
            
        