class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missingNum = 0
        nums.sort()
        for i in range(len(nums)):
            print(i ^ nums[i])
            if i ^ nums[i] != 0:
                return i
        
        return len(nums)