def min_coins(coins, amount):
    dp = [0]+[float('inf')] * amount
    for coin in coins:
        for i in range(coin, amount +1):
            dp[i] = min(dp[i], dp[i-coin]+1)
            
    if dp[amount] == float('inf'):
        return -1
    else:
        return dp[amount]
    
coins = [1,2,3]
amount = 9  
print(min_coins(coins, amount))
        