class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i :set() for i in range(numCourses)}

        for c, pre in prerequisites:
            adj[c].add(pre)

        

        visited = set()
        memo = {}

        def finder(node):

            if node in memo:
                return memo[node]

            if node in visited:
                memo[node] = False
                return False

            visited.add(node)

            for nei in adj[node]:

                res = finder(nei)
                
                if res == False:
                    memo[node] = False
                    visited.remove(node)
                    return False


            visited.remove(node)
            memo[node] = True
            return True
        
        for i in range(numCourses):
            res = finder(i)
            if res == False:
                return False
        return True


        

        