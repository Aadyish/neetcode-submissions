class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        substring = set()

        best = 0 
        l = 0 

        for i in range(0, len(s)):

            while s[i] in substring:
                substring.remove(s[l])
                l += 1

            substring.add(s[i])

            if i - l + 1 > best:
                best = i - l + 1 

        
        return best



