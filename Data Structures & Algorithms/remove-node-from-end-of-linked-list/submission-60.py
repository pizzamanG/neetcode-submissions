# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode()
        dummy.next = head

        prev = dummy
        curr = head

        count = 0 


        while curr is not None:
            curr = curr.next
            count +=1

            if count > n:
                prev = prev.next
        


        # print(prev.val, prev.next)
        remove = prev.next
        prev.next = prev.next.next
        remove.next = None
       

        return dummy.next
        



        



        
            







        