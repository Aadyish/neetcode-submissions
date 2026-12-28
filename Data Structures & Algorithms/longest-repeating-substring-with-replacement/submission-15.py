class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        best = 0
        counts = {}
        start = 0
        max_freq = 0 

            
        for i in range(len(s)):


            counts[s[i]] =  counts.get(s[i],0) + 1
            max_freq = max(max_freq, counts[s[i]])

            if (i - start + 1) - max_freq > k:
                counts[s[start]] = counts.get(s[start]) - 1
                start += 1

            best = max(best,(i - start) + 1)
             
           

        return best 
