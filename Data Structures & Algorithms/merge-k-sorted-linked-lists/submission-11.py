# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        import heapq

        q = [
            (node.val, i, node)
            for i, node in enumerate(lists)
            if node is not None
        ]

    
        heapq.heapify(q)
        dummy = ListNode()
        curr = dummy
        count = len(q)
        while q:

            _, i, node = heapq.heappop(q)
            temp = node.next
            node.next = None
            count +=1
           
            dummy.next = node
            dummy = dummy.next
            if temp is not None:
                heapq.heappush(q, (temp.val, count, temp))
        
        return curr.next




        