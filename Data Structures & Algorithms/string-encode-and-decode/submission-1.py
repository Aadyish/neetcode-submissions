class Solution:

    def encode(self, strs: List[str]) -> str:
        coded = ""
        for string in strs:
            for s in string:
                coded += chr(ord(s)+1)
            coded += "#"
            print(coded)
        return coded


    def decode(self, s: str) -> List[str]:
        decoded = []
        strdecoded = ""
        for i in s:
            if i == "#":
                decoded.append(strdecoded)
                strdecoded = ""
                continue
            strdecoded += chr(ord(i)-1)

        return decoded

