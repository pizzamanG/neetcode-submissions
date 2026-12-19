class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        

        #running total of gas. if cost[i] is more we are fucked

        #Idea - if we get to a cell with a certain amount of gas and 
        #hit a dead end. We don't need to go there again unless we have more gas #
        


        start = 0
        g = 0

        if sum(gas) < sum(cost):
            return -1

        for i in range(len(gas)):
            g += (gas[i] - cost[i])

            if g <0:
                g = 0 
                start =i +1
        
        return start
            
