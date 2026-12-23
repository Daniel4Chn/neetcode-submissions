class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missingNum = 0
        cumulativeXOR = 0
        for i in range(len(nums)):
            cumulativeXOR ^= nums[i] ^ i
        cumulativeXOR = cumulativeXOR ^ len(nums)
        return cumulativeXOR