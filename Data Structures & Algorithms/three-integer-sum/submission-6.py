class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i,val in enumerate(nums):
            if val > 0:
                break
            if i > 0 and nums[i-1] == val:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                curr = nums[l] +  val + nums[r]
                if curr > 0:
                    r -= 1
                elif curr < 0:
                    l += 1
                else:
                    res.append([nums[l],val,nums[r]])
                    l +=  1
                    r -= 1
                    while  l < r and nums[l-1] == nums[l]:
                        l += 1
                    
        return res