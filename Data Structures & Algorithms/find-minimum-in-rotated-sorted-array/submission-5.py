class Solution:
    def findMin(self, nums: List[int]) -> int:

        def search(arr ,l,  r):
            
            if l ==r:
                return arr[l]
            

            mid =    l + ((r-l))  // 2
           
            print(mid, l, r)


            l_start = arr[l]
            l_end = arr[mid]

            r_start = arr[mid+1]
            r_end = arr[r]

            print(l_start, l_end, r_start, r_end)

            # if (l_start == l_end) and (r_start == r_end):
             
            #     return min(r_start, l_start)

            
            if (l_start <= l_end) and (r_start <= r_end):
               
                if l_start < r_start:
                    return search(arr,l, mid)
                elif r_start < l_start:
                    return search(arr, mid+1, r)
            
            elif (l_start >  l_end):
                
                return search(arr, l , mid)
              
            elif (r_start > r_end):
                return  search(arr, mid+1, r)
            
  

    
        return search(nums, 0, len(nums)-1)




            



        