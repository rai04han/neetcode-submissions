class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        discount = [0]*len(prices)
        stack = []
        for i in range(len(prices)-1,-1,-1):
            while stack and prices[i] < stack[-1]:
                stack.pop()
            discount[i] = prices[i] if not stack else prices[i] - stack[-1]
            stack.append(prices[i])
        return discount

