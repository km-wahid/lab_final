def knapsack(value, weight, capacity):
    ratio = []
    for i in range(len(value)):
        v = value[i]
        w = weight[i]
        r = v/w
        ratio.append((r, v, w))
    total_val = 0
    remaining_cap = capacity
        
    ratio.sort(reverse=True, key=lambda x : x[0])
    
    for r, v, w in ratio:
        if remaining_cap == 0:
            break
        if w <= remaining_cap:
            total_val += v
            remaining_cap -= w
        else:
            fraction = remaining_cap/w
            total_val += fraction *v
            remaining_cap = 0
        
    return total_val
   
    
value = [60, 100, 120]
weight = [10, 20, 30]
capacity = 50

print(knapsack(value, weight, capacity))