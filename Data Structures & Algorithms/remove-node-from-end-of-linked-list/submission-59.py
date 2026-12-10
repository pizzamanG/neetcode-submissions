# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        count = 0
        prev = None
        curr = head

        while curr is not None:

            curr = curr.next
            count +=1 
            if count > n:
                if prev is  None:
                    prev = head
                else:
                    prev = prev.next
                
        
        if prev == None:

            temp = head.next
            head.next = None
            head = temp
            return head
        

        else:
            remove = prev.next

            if remove is None:
                prev.next  = None
            else:
            
                prev.next = remove.next
                remove.next = None
        
        return head



        



        
            







        