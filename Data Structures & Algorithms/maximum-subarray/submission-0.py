class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sol = nums[0]
        s = 0
        for num in nums:
            if s < 0:
                s = 0
            s = s + num
            sol = max(s, sol)
        return sol
            