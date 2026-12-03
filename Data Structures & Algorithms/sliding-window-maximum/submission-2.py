class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #k is the window size
        maxElemList = []
        setOfWindow = {}
        l = 0
        
        for r in range(len(nums)):
            if r - l + 1 < k:
                setOfWindow[nums[r]] = setOfWindow.get(nums[r], 0) + 1
                continue
            if r-l+1 > k:
                setOfWindow[nums[l]]-=1
                if setOfWindow[nums[l]] == 0:
                    setOfWindow.pop(nums[l])
                l+=1
            setOfWindow[nums[r]] = setOfWindow.get(nums[r], 0) + 1
            maxElem = max(setOfWindow)
            maxElemList.append(maxElem)
            
        return maxElemList

            
                