# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        count = 0 
        start = head

        while start is not None:
            count +=1
            start = start.next

        mid = count // 2


        start = head
        count = 0 

        while count < mid:
            start = start.next
            count +=1
        
        #split the 2 lists
        mid = start.next
        start.next = None

        
        
        #reverse the second half
        prev = None

        while mid is not None:
            temp = mid.next
            mid.next = prev
            prev = mid
            mid = temp

        

        dummy = ListNode()
        s = dummy
       
        first = head
        second = prev

        while second is not None:
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next

            first = first_next
            second = second_next
                
            




            

        
        
        







        

        

        
        

        