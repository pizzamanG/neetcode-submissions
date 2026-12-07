class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        from collections import Counter
        f = Counter()

        for i in nums:
            f[i] +=1
            if f[i] > 1:
                return True
        return False
        