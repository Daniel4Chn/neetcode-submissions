class Solution:
    def jump(self, nums: List[int]) -> int:
        dp = [0] * len(nums)
        if not nums:
            return 0
        dp[-1] = 0
        for i in range(len(nums)-2,-1,-1):
            numOfJumps = nums[i]
            dpValue = float('inf')
            for j in range(1,numOfJumps+1):
                if i + j < len(nums):
                    dpValue = min(dpValue, 1 + dp[i+j])
                else:
                    break
            dp[i] = dpValue
        return dp[0]