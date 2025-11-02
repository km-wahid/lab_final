def ternary(arr, target):
    left , right = 0, len(arr)-1
    while left <=right:
        third = (right - left) //3
        mid1 = (left + third)
        mid2 = (right - third)
        
        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2
        
        if target < arr[mid1]:
            right = mid1 - 1
            
        elif target > arr[mid2]:
            left = mid2 + 1
            
        else:
            right = mid2 -1
            left = mid1 +1
            
    return -1

arr = [1, 3, 5, 7, 9, 11]
target = 7
print(ternary(arr, target))