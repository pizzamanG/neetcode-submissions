class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        import heapq

        distances = defaultdict(lambda : float('inf'))
        distances[(src,0)]= 0

        adj = {}
        for start, end, price in flights:
            if start not in adj:
                adj[start] = [(price, end)]
            else:
                adj[start].append((price, end))

        
        q = [(0, src, 0)]

        heapq.heapify(q)
        visited = set()
        while q:

            cost, node, edges = heapq.heappop(q)

            if node == dst:
                return cost
            
            if node in visited:
                continue

            state = (node, edges)
            visited.add(state)
            if edges == (k+1):
                continue

            
            

        

            for price, nei in adj.get(node, []):

                new_dist = cost +  price

                if new_dist < distances[(nei, edges+1 )]:
                    distances[(nei, edges +1)] = new_dist
                    heapq.heappush(q,(new_dist, nei, edges + 1))
            
        return -1









            




        
        
 






      

        