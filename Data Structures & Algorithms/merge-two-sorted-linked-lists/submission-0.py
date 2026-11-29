# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        if list1.val<=list2.val:
            newList = list1
            list1 = list1.next
        else:
            newList = list2
            list2 = list2.next
        cur = newList
        while list1 or list2:
            print(cur.val)
            if list1 and list2:
                if list1.val<=list2.val:
                    temp = list1
                    list1 = list1.next
                    cur.next = temp
                    cur = cur.next
                else:
                    temp = list2
                    list2 = list2.next
                    cur.next = temp
                    cur = cur.next
            elif list1:
                cur.next = list1
                cur = cur.next
                list1 = None
            else:
                cur.next = list2
                cur = cur.next
                list2 = None
        return newList

            