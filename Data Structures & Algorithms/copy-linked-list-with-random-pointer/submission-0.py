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
        if not head:
            return None
        copy = Node(head.val)
        cur = head
        copy_cur = copy
        hmap = {}
        i = 1
        while cur:
            hmap[cur] = copy_cur
            next_node = cur.next
            if next_node:
                new = Node(next_node.val)
                copy_cur.next = new
            else:
                copy_cur.next = None
            cur = cur.next
            copy_cur = copy_cur.next
            i+=1
        cur = head
        copy_cur = copy
        i = 0
        while i<len(hmap):
            rand = cur.random
            if rand:
                copy_cur.random = hmap[rand]
            else:
                copy_cur.random = None
            cur = cur.next
            copy_cur = copy_cur.next
            i+=1
        return copy


