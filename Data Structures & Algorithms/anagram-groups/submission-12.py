class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dictionaries = defaultdict(list) 


        for string in strs:
            count = [0] * 26
            for s in string:
                count[ord(s)-ord('a')] += 1
            print(count)
            dictionaries[tuple(count)].append(string)

        return list(dictionaries.values())



           