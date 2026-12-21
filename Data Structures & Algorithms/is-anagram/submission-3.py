class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sdict = {

        }

        tdict = {

        }

        for i in s:
            if i in sdict:
                sval = sdict[i]
                sdict[i] = sval + 1
            else:
                sdict[i] = 1

        for j in t:
            if j in tdict:
                tval = tdict[j]
                tdict[j] = tval + 1
            else:
                tdict[j] = 1
        
        print(sdict)
        print(tdict)

        if len(sdict) != len(tdict):
            return False

        else:
            for s in sdict:
                if s not in tdict or sdict[s] != tdict[s]:
                    return False
            
            else:
                return True 