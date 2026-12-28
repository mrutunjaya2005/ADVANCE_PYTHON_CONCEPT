# SELECTION SORT
# Time Complexity is 0(n**2)
def Selectionsort(s):
    n = len(s)
    for i in range(n):
        min = i
        for j in range(i,n):
             if  s[min]>s[j]:
                min = j
        s[i],s[min] = s[min],s[i]

s = [64,32,25,45,40,51,2]
Selectionsort(s)
print(s)