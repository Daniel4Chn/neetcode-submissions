class Solution:
    def numDecodings(self, s: str) -> int:
        #the decode is 1-9 and then 10-26
        #when you are given a number you check how many different ways there are to decode the number and then you store it and then
        dp = {len(s): 1}
        for i in range(len(s)-1,-1,-1):
            if s[i] == "0":
                dp[i] = 0
            else:
                dp[i] = dp[i+1]

            if i+1 < len(s) and (s[i]=="1" or s[i]=="2" and s[i+1] in "0123456"):
                dp[i] += dp[i+2]
        return dp[0]            
        
