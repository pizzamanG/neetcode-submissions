class Solution:
    def search(self, nums: List[int], target: int) -> int:

        #if both side are ascending, check inside the bounds
        # if not and its not in the ascending one, it must be in the other


        def find(target, l , r):
           

            mid_index = l + (r - l) // 2

            if l >= r:
                if nums[mid_index] == target:
                    return mid_index
                
                return -1


            if nums[mid_index] == target:
                return mid_index

            left = nums[l]
            mid = nums[mid_index]


            right = nums[mid_index +1]
            end = nums[r]

            if (left <= mid) and (right <= end):


                if left <= target <= mid:
                    return find(target, l, mid_index)
                return find(target,mid_index+1, r)



            if (left <= mid):
                if (left <= target <=mid):
                   
                    return find(target, l, mid_index)
                return find(target, mid_index +1, r)
            
            elif (right <= end):
                if ( right <= target <= end):
                    return find(target, mid_index+1, r)
                return find(target, l, mid_index )
        
        return find(target, 0, len(nums)-1)

        
                

            


            
            


            


        