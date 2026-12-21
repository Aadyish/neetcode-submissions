import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ","")
        s = s.lower()
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        print(s)

        for i in range(len(s)):
            print(s[i],s[len(s)-i-1])
            if s[i] != s[len(s)-i -1]:
                return False
        return True 