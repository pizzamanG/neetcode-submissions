class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        import heapq

        arr = [ ((x[0]**2 + x[1]**2) ** 0.5, x) for x in points]
        heapq.heapify(arr)

        out = []
        for i in range(k):
            out.append(heapq.heappop(arr)[1])

        return out

        
        