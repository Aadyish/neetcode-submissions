class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l,r = 0, len(nums) - 1

        pivot = 0

        while l < r:

            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1 
            else:
                r = m 

        pivot = l 

        if pivot > 0 and nums[0] <= target <= nums[pivot - 1]:
            return self.check(nums,0,l-1,target)
            re
        else:
            return self.check(nums,l,len(nums)-1,target)
        


    
    def check(self, nums: List[int], l: int,r: int,target: int):
        print(l,r)
        while l <= r:
            m = (l+r) // 2
    
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m 

        return -1 
       
        
    
    
                
