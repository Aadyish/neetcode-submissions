class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        curmax = 0 

        left, right = 0, len(heights) - 1

        while left < right:
            water = (right - left) * min(heights[right],heights[left])

            if curmax < water: 
                curmax = water

            print(curmax)

            
            if heights[right] > heights[left]:
                left += 1
            else:
                right -= 1
                

        return curmax 

