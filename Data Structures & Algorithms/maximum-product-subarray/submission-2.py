class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums) # can't start from 0 as there could be negative values
        curMin, curMax = 1, 1

        for n in nums:
            tmp = curMax * n # old curMax for later curMin use
            curMax = max(n * curMax, n * curMin, n)
            curMin = min(tmp, n * curMin, n)
            res = max(res, curMax)
        return res



