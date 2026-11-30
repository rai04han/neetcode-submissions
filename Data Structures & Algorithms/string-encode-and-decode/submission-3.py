class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in strs:
            s += str(len(i)) + "#" + i
        return s

    def decode(self, s: str) -> List[str]:
        strs =  []
        l = 0
        while l < len(s):
            j = s.find("#",l)
            length = int(s[l:j])
            strs.append(s[j+1:j+1+length])
            l = j + 1 + length
        return strs
