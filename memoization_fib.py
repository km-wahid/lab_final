def memo_fib(n, memo={}):
    if n<=1:
        return n
    if n in memo:
        return memo[n]
    
    memo[n] = memo_fib(n-1,memo)+memo_fib(n-2,memo)
    return memo[n]

print(memo_fib(10))