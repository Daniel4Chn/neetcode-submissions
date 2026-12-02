class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        dp = {}
        curr = ""
        for i in range(len(s)-1,-1,-1):
            curr = s[i] + curr
            
            for j in range(1, len(curr)+1):
                first = curr[:j]
                remaining = curr[j:]
                if first in wordDict and (remaining == "" or dp.get(remaining, False)):
                    dp[curr] = True
                    break
            if curr not in dp:
                dp[curr] = False
        return dp[s]
                    
        
        