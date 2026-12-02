# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge2Lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            out = ListNode()
            cur = out
            head1 = list1
            head2 = list2
            while head1 and head2:
                if head1.val<=head2.val:
                    cur.next = head1
                    cur = cur.next
                    head1 = head1.next
                else:
                    cur.next = head2
                    cur = cur.next
                    head2 = head2.next
            if head1:
                cur.next = head1
            if head2:
                cur.next = head2
            return out.next
        
        def solve(lists):
            k = len(lists)
            if k==0:
                return None
            if k==1:
                return lists[0]
            return merge2Lists(solve(lists[:k//2]),solve(lists[k//2:]))
        
        return solve(lists)




