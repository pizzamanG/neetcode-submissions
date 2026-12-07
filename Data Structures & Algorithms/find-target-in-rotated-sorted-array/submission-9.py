class Solution:
    def search(self, nums: List[int], target: int) -> int:


        def search_helper(array, target, l, r):
            mid = l + (r - l) // 2

            if (l == r) and array[l] == target:
                return l
            if (l==r) and array[l] != target:
                print(l, r)
                return -1
            
           

            l_start = array[l]
            l_end = array[mid]

            r_start = array[mid+1]
            r_end = array[r]

            if ( l_start <= l_end ) and  ( r_start <= r_end ):

                if l_start <= target <= l_end:
                    
                    return search_helper(array, target, l, mid)

                return search_helper(array, target, mid+1, r)
            

            elif (r_start <= r_end):
                if r_start <= target <= r_end:
                    print(r_start, l, r, mid)

                    return search_helper(array, target, mid+1, r)
                return search_helper(array, target, l, mid)

            elif (l_start <= l_end):
                if l_start <= target <= l_end:
                    return search_helper(array, target, l, mid)
                return search_helper(array, target, mid+1, r)
        return search_helper(nums, target, 0, len(nums)-1)
            
                
            

            


        
        