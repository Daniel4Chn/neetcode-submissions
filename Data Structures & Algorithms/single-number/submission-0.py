class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        setOfNums = {}
        for i in range(len(nums)):
            setOfNums[nums[i]] = setOfNums.get(nums[i], 0) + 1
        for k,v in setOfNums.items():
            if v == 1:
                return k
        