class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #biggest seq = 8
        #highest = 20
        #lowest = 2

        #cannot sort the array

        #we could make a hashmap
        #if the char lower is not in the hashmap, we have a new sequence
        #we can keep going until we reach the end and store
        #if a lower is in there - we can keep going


        num_set = set(nums)
        best = 0 
        for i in nums:

            if i-1 in num_set:
                continue
            
            if i-1 not in num_set:
                count = 0
                next_num = i
                while next_num in num_set:
                    count +=1
                    next_num = next_num +1
                best = max(best, count)

        return best
                





        

        