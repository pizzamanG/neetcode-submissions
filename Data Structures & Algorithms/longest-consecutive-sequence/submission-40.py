class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for i in nums:
            seen.add(i)


        best = 0 

        count = 1


        for i in nums:
            if (i-1) in seen:
                continue
            
            elif (i-1) not in seen:
                num = i
                while (num+1) in seen:
                    num = num +1

                    count +=1
                
            best = max(best, count)
            count = 1
        
        return best






        