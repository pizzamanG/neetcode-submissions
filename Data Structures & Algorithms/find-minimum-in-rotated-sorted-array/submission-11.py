class Solution:
    def findMin(self, nums: List[int]) -> int:

        def finder(l, r):
            if l == r:
                return nums[l]

            mid = l + (r - l) // 2

            left_start = nums[l]
            left_end = nums[mid]

            right_start = nums[mid+1]
            right_end = nums[r]


            if (left_start <= left_end) and (right_start <= right_end):
                if left_start < right_start:
                    return finder(l, mid)
                return finder(mid+1, r)

            if left_start > left_end:
                return finder(l, mid)
            
            if right_start > right_end:
                return finder(mid+1, r)
        
        return finder(0, len(nums)-1)

        