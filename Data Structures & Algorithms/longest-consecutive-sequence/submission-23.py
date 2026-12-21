class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0

        counter = 0
        maxseq = 0
        maxnum = max(nums) 
        minnum = min(nums)
        length = (maxnum - minnum) + 1 
        
        x = [0] * length
        
        
        for i in nums: 
            print(i)
            x[i-minnum] = 1 
        
        
        print(x)
        for j in range (len(x)):
            if x[j] == 1:
                counter += 1
            elif x[j] == 0:
                maxseq = max(maxseq,counter)
                counter = 0 

        maxseq = max(maxseq,counter)
        return maxseq


