# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        out = res
        while l1 or l2:
            if l1 and l2:
                val = out.val+l1.val+l2.val
                digit = val%10
                carry = val//10
                out.val = digit
                out.next = ListNode(carry)
                out = out.next
                l1 = l1.next
                l2 = l2.next
            elif l1 and not l2:
                val = out.val+l1.val
                digit = val%10
                carry = val//10
                out.val = digit
                out.next = ListNode(carry)
                out = out.next
                l1 = l1.next
            else:
                val = out.val+l2.val
                digit = val%10
                carry = val//10
                out.val = digit
                out.next = ListNode(carry)
                out = out.next
                l2 = l2.next
        prev = res
        cur = prev.next
        while cur:
            if not cur.next and cur.val==0:
                prev.next = None
            prev = cur
            cur = cur.next
        return res