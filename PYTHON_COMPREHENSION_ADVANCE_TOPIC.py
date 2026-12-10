# COMPREHENSION ARE 3 TYPE
# 1---LIST COMPREHENSION

# SYNTAX--1
# WITHOUT COMPREHENSION
'''n  = int(input('Enter a number: '))
out = []
for i in range(0,n+1):
    out.append(i)
print(out)
'''

# WITH COMPREHENSION
'''result = [i for i in range(0,11)]
print(result)'''

'''res = [i for i in range(0,int(input('Enter a Number:'))+1)]
print(res)'''

# QN---1 WAP TO CREATE A COLLECTION LIKE THIS [2,4,6,8,10]
'''even = [i for i in range(2,11) if i % 2 == 0]
print(even)
'''

# SYNTAX---2
# WITHOUT COMPREHENSION
'''n = 4
out = []
for i in range(1,n+1):
    if i % 2 == 0:
        out.append('even')
    else:
        out.apppend('Odd')
print(out)
'''

# WITH COMPREHENSION
# a = ['Even' if i%2==0 else 'Odd' for i in range(1,5)]
# print(a)

'''res = ['Even' if i % 2 == 0 else 'Odd' for i in range(1,6)]
print(res)'''

# SYNTAX---3
# WITHOUT COMPREHENSION
'''a = [1,2]
b = [3,4]
out = []
for i in a:
    for j in b:
        out.append((i,j))
print(out)
'''
# WITH COMPREHENSION
'''res = [(i,j) for i in range(1,5) for j in range(1,5)]
print(res)
'''

'''n = eval(input('Enter a List: '))
n1 = eval(input('Enter a List2: '))
result = [(i,j) for i in n for j in n1]
print(result)
'''

'''result = [(i,j) for i in eval(input('Enter a List: ')) for j in eval(input('Enter a List2: '))]
print(result)
'''

# 2---->SET COMPREHENSION
# SYNTAX---1
'''result = {i for i in range(0,11)}
print(result)
'''

# SYNTAX---2
'''res = {'Even' if i % 2 == 0 else 'Odd' for i in range(1,6)}
print(res)
'''

# SYNTAX---3
'''res = {(i,j) for i in range(1,5) for j in range(1,5)}
print(res)
'''

# ZIP FUNCTION()
'''l = ['Priyanshu','Rahul','Virat','Dhoni']
l1 = [70,80,75,85]
# print(list(zip(l,l1)))
a = zip(l,l1)
print(list(a))
'''


# 3---->DICTIONARY COMPREHENSION
# syntax--1
# WITHOUT COMPREHENSION
'''a = [1,2,3,4,5,6]
out = {2:2,4:4,6:6}
for i in a:
    if i % 2 == 0:
        out[i] = i
print(out)
'''

# WITH COMPREHENSION
# print({i:i for i in [1,2,3,4,5,6] if i % 2 == 0})

# syntax---2
# WITHOUT COMPREHENSION
'''names = ['Amit','Rahul','Priya','Sneha']
marks = [45,75,85,50]
d = {}
for i,j in zip(names,marks):
    if j > 60:
        d[i] = j
print(d)
'''

# WITH COMPREHENSION
'''names = ['Amit','Rahul','Priya','Sneha']
marks = [45,75,85,50]
d = {i:j for i,j in zip(names,marks) if j > 60}
print(d)
'''

# SYNTAX----3
# WITHOUT COMPREHENSION
'''names = ['Ronaldo','Messi','MBAPPE','JUDE BELLINGHAM']
scores = [180,179,150,130]
d = {}
for i,j in zip(names,scores):
    if j > 160:
        d[i] = 'Balondoor'
    else:
        d[i] = 'No Ballondoor'
print(d)
'''

# WITH COMPREHENSION
'''names = ['Ronaldo','Messi','MBAPPE','JUDE BELLINGHAM']
scores = [180,179,150,130]
d = {i:'Win Balandoor' if j >=160 else 'Not win Ballondoor' for i,j in zip(names,scores)}
print(d)
'''
