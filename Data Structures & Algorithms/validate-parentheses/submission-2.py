class Solution:
    def isValid(self, s: str) -> bool:
        brack = {')':'(',']':'[','}':'{'}
        stack = []
        for i in s:
            if i in brack:
                if  not stack or stack.pop() != brack[i]:
                    return False
            else:
                stack.append(i)
        
        return not stack

