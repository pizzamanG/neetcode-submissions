class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freqs = {}
        rev_freqs = {}
        output = []

        for num in nums:

            freqs.setdefault(num, 0) 
            freqs[num] +=1

        for num, count in freqs.items():
            rev_freqs.setdefault(count, []).append(num)

        count = 0
        start = len(nums)


        while count <k:
            if start in rev_freqs:
                for i in rev_freqs[start]:
                    output.append(i)
                    count += 1
               

            start -= 1

        return output


        
        

        

        



        