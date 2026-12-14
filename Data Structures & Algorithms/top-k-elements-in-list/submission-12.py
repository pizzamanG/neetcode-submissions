class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        from collections import Counter
        freq = Counter(nums)

        rev_freq = {i:[] for i in range(len(nums)+1)}

        for key in freq.keys():
            count = freq[key]
            rev_freq[count].append(key)
        
        total = len(nums) 
        count = k 
        out = []

        while count != 0:
            if rev_freq[total] != []:
                for res in rev_freq[total]:
                    out.append(res)
                    count -=1
            
            total -=1
        
        return out




        