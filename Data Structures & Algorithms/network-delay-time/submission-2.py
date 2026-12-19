class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:


        #arrival time is edge + total
        #dijkstra can help here I think
        # find the best path to each node
        # then take the max from that array
        # if a node is missing it will still be set to inf. so we return -1
        #if the max of the array is inf


        import heapq
        adj = {i:[] for i in range(1,n+1)}
        for i in times:
            u_i, v_i, t_i = i

            adj.setdefault(u_i, []).append([v_i, t_i])

        q = [[0, k]]

        arr = [float('inf') for i in range(0,n+1)]
        arr[k] = 0
        
        while q:
            distance, node = heapq.heappop(q)
         
            for nei in adj[node]:
                nei_n , nei_dist = nei

                if distance > arr[node]:
                    continue
               
                if (distance + nei_dist) < arr[nei_n]:
                
                    arr[nei_n] = distance + nei_dist
                    heapq.heappush(q, [distance + nei_dist, nei_n])
        
        arr = arr[1:]
        if max(arr) == float('inf'):
            return -1
        return max(arr)





     


        