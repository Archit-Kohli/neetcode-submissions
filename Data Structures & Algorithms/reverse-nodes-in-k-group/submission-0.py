# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverseGroup(start: Optional[ListNode], k: int):
            prev = None
            cur = start
            count = 0
            while cur and count < k:
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp
                count += 1
            return prev, cur

        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy
        cur = head

        while cur:
            probe = cur
            steps = 0
            while probe and steps < k:
                probe = probe.next
                steps += 1
            if steps < k:
                break

            group_tail = cur
            new_group_head, next_group_start = reverseGroup(cur, k)

            group_prev.next = new_group_head
            group_tail.next = next_group_start

            group_prev = group_tail
            cur = next_group_start

        return dummy.next