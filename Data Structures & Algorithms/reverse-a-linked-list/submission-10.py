# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        

        prev = None
        curr = head

        if curr is None:
            return None
        
        if curr.next is None:
            return curr

        while curr.next is not None:

            temp = curr.next
            curr.next = prev

            prev = curr
            curr = temp

        if temp is not None:
            temp.next = prev
        
        return temp
        