class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maxwater = 0 
        l,r = 0, len(heights) -1

        #for i in range len(heights):
        while l < r:
            minheight = min(heights[l], heights[r])
            volume = minheight*(r-l)

            if maxwater < volume:
                maxwater = volume
            
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return maxwater

            
