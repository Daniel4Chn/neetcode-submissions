class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {0:0}
        for coin in coins:
            dp[coin] = 1
        
        for i in range(1, amount+1):
            if i in dp:
                continue
            #i is 2
            #find the smallest total
            minCoins = float('inf')
            for coin in coins:
                remainder = i-coin
                
                if remainder >= 0 and remainder in dp:
                    minCoins = min(minCoins, 1+dp[remainder])
            if minCoins != float('inf'):
                dp[i] = minCoins
                
        return dp.get(amount, -1)
           
