# BUBBLE SORT IS USED TO SORT THE VALUE IN INCREASING ORDER
def bubblesort(a):
    n = len(a)
    for i  in range(n):
        for j in range(0,n-1-i):
            if a[j] > a[j+1]:
                a[j],a[j+1] =a[j+1],a[j]

a = [64,32,25,20,45,15]
bubblesort(a)
print(a)