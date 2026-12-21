class Solution:



    def search(self, nums: List[int], target: int) -> int:

        def bsearch(l,r):

            if l > r :
                return -1

            
            mid = l + (r-l) // 2

            if  nums[mid] == target:
                return mid 
            
            if target < nums[mid]:
                return bsearch(l, mid-1)
            
            return bsearch(mid+1, r)
        

        return bsearch(0, len(nums)-1)

