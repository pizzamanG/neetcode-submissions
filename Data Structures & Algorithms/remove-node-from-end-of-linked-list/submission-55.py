# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        count = 1

      

        dummy = ListNode()
        dummy.next = head

        n_pointer_prev = dummy
        n_pointer = dummy.next


        tail = head


        while tail.next is not None:

           
            if count >=n:
                n_pointer_prev = n_pointer
                n_pointer = n_pointer.next
            
            count +=1
            tail = tail.next
        

        temp = n_pointer.next
        n_pointer.next = None
        n_pointer_prev.next = temp

        return dummy.next



        

