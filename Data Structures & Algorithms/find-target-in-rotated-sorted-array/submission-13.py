class Solution:
    def search(self, nums: List[int], target: int) -> int:


        def finder(l, r):
           
            if (l ==r):
                if nums[l] == target:
                    return l
                return -1
           
        
            mid = l + (r - l) // 2

            print(l, r, mid)

            l_start = nums[l]
            l_end = nums[mid]

            r_start = nums[mid+1]
            r_end = nums[r]

       
            

            if (l_start <= l_end) and (r_start <= r_end):

                if l_start <= target <= l_end:
                    return finder(l, mid)
                elif r_start <= target <=r_end:
                    return finder(mid+1, r)
                
                return -1


            elif l_start > l_end:
                if r_start <= target <= r_end:
                    return finder(mid+1, r)
                else:
                    return finder(l, mid)
            
            elif r_start  > r_end:
                if l_start <= target <= l_end:
                    return finder(l, mid)
                return finder(mid+1, r)
            
           
        
        return finder(0, len(nums)-1)
            





        