class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left = []
        right = []

        left_sum = 1
        for i in nums:
            left_sum *= i
            left.append(left_sum)

        right_sum = 1

    
        for i in nums[::-1]:
            right_sum *= i
            right.append(right_sum)

        arr = []
       
        for i in range(len(nums)):
            left_total = left[i-1] if i >0 else 1
            
            right_index = (len(nums)-1) - (i+1)

            right_total = right[right_index] if right_index >=0 else 1
            # print(nums[i], right_total)

            total = left_total * right_total

            arr.append(total)
        
        return arr

        
       
