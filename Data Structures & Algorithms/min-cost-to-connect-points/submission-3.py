class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:


        #let's make this the coin change problem.
        #OR dijkstra.
        #WHAT if we connect them FULLY and strip away edges

        adj = {}

        edges = []
        cost = 0 

        for  i in range(len(points)):
            for j in range(i+1, len(points)):

                xi,yi = points[i]
                xj, yj = points[j]

                dist = abs(xi - xj) + abs(yi- yj)

                # adj.setdefault((xi, yi), set()).add( (xj, yj) ) 
                # adj.setdefault((xj, yj), set()).add ( (xi,yi) )

                edges.append( (dist, (xi,yi), (xj,yj)))
                
        

        edges = sorted(edges, key = lambda x : x[0])

        
        
        def dfs(start, finish):
            visited.add(start)

            if start not in adj:
                return False
            
            if start == finish:
                return True

            for nei in adj[start]:
                if nei not in visited:
                    res = dfs(nei, finish)
                    if res == True:
                        return res
            return False
 
        count = 0 
        for edge in edges:
            visited = set()
            dist, i, j = edge
           
            if dfs(i, j) ==True:
                
                continue


            else:
                adj.setdefault(j, set()).add(i ) 
                adj.setdefault(i, set()).add(j )
                cost += dist
                count +=1
            
            if count == len(points)-1:
                return cost
           
            
             
        
        return cost






        


        

        

            



