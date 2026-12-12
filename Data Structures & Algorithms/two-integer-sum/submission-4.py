class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,val in enumerate(nums):
            compli = target - val
            if compli in seen:
                return [seen[compli],i]
            seen[val] = i
        