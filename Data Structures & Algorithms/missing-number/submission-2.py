class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        missingNum = 0
        while missingNum < len(nums):
            if missingNum != nums[missingNum]:
                return missingNum
            missingNum+=1
        return missingNum