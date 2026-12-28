# INSERTION SORT

def Insertiosort(a):
    n = len(a)
    for i in range(1,n):
        key = a[i]
        j = i-1
        while j>=0 and key<a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key

a = [64,25,32,20,40,15]
Insertiosort(a)
print(a)