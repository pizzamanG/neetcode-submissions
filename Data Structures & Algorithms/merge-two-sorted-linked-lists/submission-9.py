# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        h1 = list1
        h2 = list2

        dummy = ListNode()
        start = dummy
        while h1 is not None and h2 is not None:

            if h1.val <= h2.val:
                
                temp = h1.next
                dummy.next = h1
                dummy = h1
                h1 = temp
                
               
               
            else:
                temp = h2.next
                dummy.next = h2
                dummy = h2
                h2 = temp
        
        if h1 is not None:
            dummy.next = h1
        elif h2 is not None:
            dummy.next = h2
        
        return start.next


        