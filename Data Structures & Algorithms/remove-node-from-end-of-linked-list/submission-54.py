# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        count = 1
        n_pointer_prev = None
        n_pointer =head


        tail = head

        if tail.next is None:
            return None


        while tail.next is not None:
           
            tail = tail.next

            if count >=n:
                n_pointer_prev = n_pointer
                n_pointer = n_pointer.next
        
            count +=1
            
         

        # n_pointer_prev = n_pointer
        # n_pointer = n_pointer.next
            

        print( count, n_pointer_prev, n_pointer.val, tail.val)



        if n_pointer_prev != None:
            n_pointer_prev.next= n_pointer.next
            n_pointer.next = None

        
        # if n_pointer ==None:
        #     print("goon")
        #     t = head.next
        #     head.next = None
        #     return t
        
        if n_pointer_prev == None:
            print("fap")
            t = head.next
            head.next = None
           
            return t
        
        
        
            
  

        return head
        

        



        