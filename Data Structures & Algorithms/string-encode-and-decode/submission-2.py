class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for i in strs:
            delim = str(len(i)) + "#"
            res = res + delim + i

        return res

    def decode(self, s: str) -> List[str]:
        
        res = []
        i = 0 

        while i < len(s):

            j = i 
            while s[j] != "#":
                j += 1
            
            count = int(s[i:j])
            print(count)

            res.append(s[j+1:j + 1+ count])

            i = j + 1 + count
        
        return res