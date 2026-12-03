class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #given nums, return the length of longest strictly increasing subsequence

        #subsequence is a sequence that can be derived from the given sequence by dleeting some or no elements without changing the relative order of the remaining chars

        dp = [1] * len(nums)
        
        for i in range(len(nums)):
            
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i],dp[j]+1)
        return max(dp)