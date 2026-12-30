# GREEDY ALGORITHIM DSA
def max_min_diff(arr):
    arr.sort()
    n = len(arr)
    mid = n//2
    max_diff = 0
    min_diff = 0
    j = n-1
    for i in range(mid):
        max_diff = max_diff+abs(arr[i]-arr[j])
        j -=1
        min_diff = min_diff+abs(arr[2*i]-arr[2*i+1])

        # print(Max)
        # print(Min)
    return max_diff,min_diff
arr = [12,5,25,10,2,15,8,30]
maximum,minimum=max_min_diff(arr)
print(maximum)
print(minimum)