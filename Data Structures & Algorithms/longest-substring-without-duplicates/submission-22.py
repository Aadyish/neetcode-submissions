class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        prev = {} # letter, index
        length = 1
        longest = 0
        start = 0 # index of start of the string


        for index, letter in enumerate(s):
            if letter not in prev:
                prev[letter] = index
                length = (1 + index) - start
                if longest < length:
                    longest = length

            else:
                newstart = prev[letter] + 1
                print("old start is: ", start ,"New start is: " ,newstart )
                while newstart > start:
                    print(s[start])
                    prev.pop(s[start])
                    start += 1
                start = newstart
                prev[letter] = index
            
            print(prev,longest)

        return longest
                




        

