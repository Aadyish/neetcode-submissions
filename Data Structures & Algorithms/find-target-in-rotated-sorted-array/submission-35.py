class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l,r = 0, len(nums) - 1

        while l <= r:

            m = (l + r) // 2

            if nums[m] == target:
                return m 

            #left array sorted

            if nums[m] > nums[r]:
                
                if nums[l] <= target < nums[m]: # if target is in range of sorted array
                    r = m - 1
                else:
                    l = m + 1
            # right array sorted         
             
            else:

                if nums[m] < target <= nums[r]: # if target is in range of sorted array
                    l = m + 1
                
                else:
                    r = m - 1

            # what if both arrays sorted? 
        
        return -1 
        


            


        