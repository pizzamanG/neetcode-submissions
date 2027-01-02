# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        carry = 0
        power = 0
        dummy = ListNode()
        head = dummy
        while l1 is not None or l2 is not None or carry:
            subtotal = carry
            if l1 is not None:
                v1 = l1.val
                subtotal +=v1
                l1 = l1.next
            if l2 is not None:
                v2 = l2.val
                subtotal += v2
                l2 = l2.next


            carry = subtotal // 10
            digit = subtotal % 10

            head.next = ListNode(digit)
            head = head.next
            print(head.val)
        
        return dummy.next
        





        