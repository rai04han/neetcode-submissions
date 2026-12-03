class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        countT = {}
        window = {}

        for i in t:
            countT[i] = 1 + countT.get(i,0)


        have = 0 
        need = len(countT)
        res = [-1,-1]
        resLen = float('infinity')
        l = 0
        for r in range(len(s)): 
            c = s[r]
            window[c] = 1 + window.get(c,0)
            if c in countT and countT[c] == window[c]:
                have += 1
            while have == need:
                if ((r-l+1) < resLen):
                    res = [l,r]
                    resLen = (r - l + 1)
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l  += 1

        left,right = res
        return s[left:right+1] if resLen != float('infinity') else "" 

