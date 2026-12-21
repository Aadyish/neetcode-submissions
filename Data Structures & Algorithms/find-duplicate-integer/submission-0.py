class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        num = set()

        for i in nums:
            if i in num:
                return i
            else:
                num.add(i)