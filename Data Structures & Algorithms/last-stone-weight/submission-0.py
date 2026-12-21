class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq

        q = [-i for i in stones]
        heapq.heapify(q)

        while q:

            stone1 =  - heapq.heappop(q)

            if not q:
                return stone1

            stone2 =  - heapq.heappop(q)
            print(stone1, stone2)
            if stone1 == stone2:
                continue
            
            else:
                new_stone = max(stone1,stone2) - min(stone1, stone2)
                heapq.heappush(q, -new_stone)
        return 0

        