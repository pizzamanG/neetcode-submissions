# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        dummy = ListNode()
        left = head
        dummy.next = left

        curr = head


        size = 0
        while curr is not None:
            size +=1 
            curr = curr.next
        
        mid = head

        for _ in range((size +1) //2  -1 ):
            mid = mid.next
        

        right_pointer = mid.next
        mid.next = None
        right_pointer_prev = None
       

        while right_pointer is not None:
            temp = right_pointer.next
            right_pointer.next = right_pointer_prev 
            right_pointer_prev = right_pointer
            right_pointer = temp

        right_pointer = right_pointer_prev

        while right_pointer is not None:

            temp_left = left.next
            temp_right = right_pointer.next

            left.next = right_pointer
            right_pointer.next = temp_left

            left = temp_left
            right_pointer = temp_right
                    

        
        






        
       
        
        

        