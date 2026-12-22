class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n+1)
        offset = 1
        for i in range(1,n+1):
            if i == offset:
                dp[i] = 1
                offset*=2
                print(offset)
            else:
                
                dp[i] = dp[(offset//2)]+ dp[i-(offset//2)]
        return dp