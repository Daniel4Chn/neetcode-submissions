class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProduct = nums[0]
        # for i in range(len(nums)):
        #     product = nums[i]
        #     maxProduct = max(maxProduct, product)
        #     for j in range(i+1, len(nums)):
        #         product *= nums[j]
        #         maxProduct = max(maxProduct, product)
        # return maxProduct
        #go from bottom up 
        
        currMin = nums[0]
        currMax = nums[0]

        for i in range(1,len(nums)):
            possibleCurrMax = currMax * nums[i]
            possibleCurrMin = currMin * nums[i]
            currMin = min(possibleCurrMin, possibleCurrMax, nums[i])
            currMax = max(possibleCurrMax, possibleCurrMin, nums[i])
            maxProduct = max(maxProduct, currMax)
        return maxProduct

