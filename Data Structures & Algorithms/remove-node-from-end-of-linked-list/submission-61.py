# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode()
        dummy.next = head
        curr = dummy

    
        count = 0
        prev = dummy

        while curr.next is not None:
            curr = curr.next
            count +=1

            if count > n:
                prev = prev.next
            
          
            

        
        
        temp = prev.next.next
        remove = prev.next
        remove.next = None
        prev.next = temp

        return dummy.next

 



        
        