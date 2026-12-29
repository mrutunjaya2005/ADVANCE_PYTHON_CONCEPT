# QUICK SORT
# TIME COMPLEXITY--0(n log n)
# WORST CASE---0(n**2)
def QuickSort(arr,left,right):
    if left < right:
        p=partition(arr,left,right)
        QuickSort(arr,left,p-1)
        QuickSort(arr,p+1,right)
def partition(arr,left,right):
    pivot = arr[left]
    i = left+1
    j = right
    while True:
        while i<j and arr[i]<pivot:
            i = i+1
        while i<j and arr[j]>pivot:
            j = j-1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
        else:
            break
    arr[left],arr[j]=arr[j],arr[left]
    return j

arr = [22,35,20,15,40,5]
QuickSort(arr,0,len(arr)-1)
print(arr)