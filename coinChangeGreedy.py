def coinchange(coins, amount):
    result = []
    coins.sort(reverse=True)
    
    for coin in coins:
        while amount >= coin:
            amount -= coin
            result.append(coin)
            
    return result
    
    
coins = [1,2,5,10,20,50,100,500]
amount = 93

print(coinchange(coins, amount))