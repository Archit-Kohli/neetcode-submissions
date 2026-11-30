# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        total = 0
        cur = head
        while cur:
            cur = cur.next
            total+=1
        rem = total-n
        count = 0
        prev = None
        cur = head
        while cur:
            # print(cur.val,count)
            if count==rem:
                if prev:
                    prev.next = cur.next
                else:
                    head=head.next
                break
            prev = cur
            cur = cur.next
            count+=1
        return head