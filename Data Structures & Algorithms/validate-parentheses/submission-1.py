class Solution:
    def isValid(self, s: str) -> bool:
        par = {']':'[','}':'{',")":"("}
        stack = []
        for i in s:
            if i in par:
                if not stack or stack.pop() != par[i]:
                    return False
            else:
                stack.append(i)

        return not stack

            