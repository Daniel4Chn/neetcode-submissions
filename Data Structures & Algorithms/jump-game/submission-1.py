class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dpTable = [False] * len(nums)
        dpTable[-1] = True
        n = len(nums) - 2
        while n >= 0:
            valueOfN = nums[n]
            isTrue = False
            for i in range(valueOfN+1):
                if (n+i) > len(dpTable)-1:
                    break
                if dpTable[n+i] == True:
                    isTrue = True
                    break
                
            if isTrue:
                dpTable[n] = True
            n-=1
        return dpTable[0]
