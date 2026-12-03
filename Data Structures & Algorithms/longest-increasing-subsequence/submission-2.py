class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #given nums, return the length of longest strictly increasing subsequence

        #subsequence is a sequence that can be derived from the given sequence by dleeting some or no elements without changing the relative order of the remaining chars

        dp = [1] * len(nums)
        #7 dp[6] = 1
        #3, 7 b/c 7 > 3 then dp[5] = 2
        #3,3,7 dp[4] = 2
        #2,3,3,7 so then dp[3] = 3
        #4,2,3,3,7 that is dp[2] = 2
        #1,4,2,3,3,7 that is dp[1] = 4
        #9,1,4,
        for i in range(len(nums)-1,-1,-1):
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)