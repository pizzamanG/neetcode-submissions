class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adj = {}

        for pair in prerequisites:
            course, pre = pair
            if course not in adj:
                adj[course] = []
                adj[course].append(pre)
            else:
                adj[course].append(pre)


        def dfs(course, visited):

            if course in visited:
                return False
            
          

            if course not in adj:
                return True
            
            visited.add(course)

            for pre in adj[course]:
                res = dfs(pre, visited)

                if res == False:
                    return False
            
            
            visited.remove(course)
            adj[course] = {}
            return True
        
        visited = set()
        for i in range(numCourses):
            if dfs(i, visited) == False:
                return False
        
        return True
        

            


        
