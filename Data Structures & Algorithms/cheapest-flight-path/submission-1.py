class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        import heapq

        distances = defaultdict(lambda: float('inf'))
        distances[(src, 0)] = 0

        visited = set()

        adj = {}
        for start, end, price in flights:
            if start not in adj:
                adj[start] = [(price, end)]
            else:
                adj[start].append((price, end))
        


        h = [(0,src,0)]
        heapq.heapify(h)

        while h:
            cost, node, flights_taken = heapq.heappop(h)


            if node == dst:
                return cost

            if flights_taken == k+1:
                continue
            
            state = (node, flights_taken)

            if state in visited:
                continue
            
            visited.add(state)

      
            

            for price, nei in adj.get(node, []):

                new_cost = cost + price
                new_state = (nei, flights_taken+1)

                if new_cost < distances[new_state]:
                    distances[new_state] = new_cost
                    heapq.heappush(h, (new_cost, nei, flights_taken + 1))
            
        
        return -1
            


            




        
        
 






      

        