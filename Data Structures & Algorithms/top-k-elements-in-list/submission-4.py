class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = [[] for i in range(len(nums) + 1)]
        count = {}
        
        for i in nums:
            count[i] = 1 + count.get(i,0)
        
        for num,val in count.items():
            freq[val].append(num)
        
        for x in range(len(freq)-1,0,-1):
            for num in freq[x]:
                res.append(num)
                if len(res) == k:
                    return res

