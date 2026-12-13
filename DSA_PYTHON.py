# ARRAYS
# DYNAMIC ARRAYS
# 1---LIST ARE INTERNALLY USE DYNAMIC ARRAY
# CREATING OUR OWN LIST
# 1---CREATE LIST
# 2--LEN
# 3--APPEND
# 4--PRINT
# 5--INDEXING
# 6--POP
# 7--CLEAR
# 8--FIND
# 9--INSERT
# 10--DELETE
# 11--REMOVE

# 1---CREATE A LIST
'''import ctypes
class MyList():
    def __init__(self):
        self.size = 1
        self.n = 0
        self.A=self.__make__array(self.size)
    def __make__array(self,capacity):
        return (capacity*ctypes.py_object)()
list = MyList()
type(list)
print(list)
'''

# ARRAY INSERTION
from array import *
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter element:')))
for x in arr:
    print(x,end=" ")
'''

# ARRAY SEARCHING
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter element:')))

search = int(input('Enter Search Element index:'))
arr.index(search)

print(search)
'''

# ARRAY TRAVERSAL
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter element:')))
for x in arr:
    print(x,end=" ")
'''

# ARRAY DELETION
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter element:')))
delete = int(input('Enter Delete Element index:'))
arr.pop(delete)

for x in arr:
    print(x,end=" ")
'''

# ARRAY UPDATION
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter element:')))
pushing = int(input('Enter Pushing Element index:'))
newvalue = int(input('Enter New Value index:'))
arr[pushing] = newvalue
for x in arr:
    print(x,end=" ")
'''

# ARRAY REVERSE
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter next element:')))
start = 0
end = len(arr)-1
while start < end:
    temp = arr[start]
    arr[start] = arr[end]
    arr[end] = temp
    start += 1
    end -= 1
for x in arr:
    print(x,end=" ")
'''

# ARRAY MAXIMUM IN ARRAY
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter next element:')))
max = arr[0]
for i in range(0,n):
    if arr[i] > max:
        max = arr[i]
print('Maximum element is ',max)
'''

# ARRAY MINIMUM IN ARRAY
'''arr = array('i',[])
n = int(input('Enter a Number:'))
for i in range(0,n):
    arr.append(int(input('Enter next element:')))
min = arr[0]
for i in range(0,n):
    if arr[i] < min:
        min = arr[i]
print('Minimum element is ',min)
'''





