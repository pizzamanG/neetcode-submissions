class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        pres = {}
        memo = {}


        for c in prerequisites:
            course, pre =  c
            pres.setdefault(course, []).append(pre)

        visited = set()
        def finder(course):

            if course in memo:
                return memo[course]

            if course in visited:
                return False
    
            if course not in pres:
                return True

            visited.add(course)

            for pre in pres[course]:
                res = finder(pre)

                if res == False:
                    visited.remove(course)
                    return res
            
            visited.remove(course)
            memo[course] = res
            return res
        

        for c in range(numCourses):
            r = finder(c)
            if r == False:
                return False
        
        return True
            



            


        