import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #k is the window size
        maxElemList = []
        empty = []
        currentElements = []
        heapq.heapify(empty)
        l = 0
        
        for r in range(len(nums)):
            if r - l + 1 < k:
                currentElements.append(nums[r])
                heapq.heappush(empty, (-nums[r], r))
                continue
            if r-l+1 > k:
                l+=1
            
            heapq.heappush(empty, (-nums[r], r))
            while empty[0][1] < l:
                heapq.heappop(empty)
            maxElemList.append(empty[0][0] * -1)
            
        return maxElemList

            
                