class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        stack = []
        for i,val in enumerate(temperatures):
            while stack and stack[-1][1] < val:
                ind,value = stack.pop()
                result[ind] = i - ind
            stack.append([i,val])
        return result

