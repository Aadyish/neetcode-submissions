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

        # create a new node
        # run trough with normal way
        # run again using random 

        copies = {None: None}

        cur = head 

        while cur:
            copies[cur] = Node(cur.val)
            cur = cur.next 
        
        cur = head

        while cur: 

            cur_copy = copies[cur]
            cur_copy.next = copies[cur.next]
            cur_copy.random = copies[cur.random]
            cur = cur.next 

        return copies[head]