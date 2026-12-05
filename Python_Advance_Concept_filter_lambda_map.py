# PYTHON ADVANCE CONCEPT FILTER LAMBDA AND MAP FUNCTION
#  LAMBDA FUNCTION
# syntax 1---> var = lambda: statement block
# synatx 2---> var = lambda: statement block
# synatx 3---> var = lambda args: tsb if(condition) else fsb

# example
# a = lambda x:x**2
# print(a(5))

# n = lambda n:print('Even') if n % 2 == 0 else print('Odd')
# n(5)

# n = lambda n = int(input('Enter a Number:')) : print('EVEN ') if n % 2 == 0 else print('Odd')
# n()

# def double(x):
#     return x*2

# double = lambda x: x * 2
# print(double(4))

# cube = lambda x: x**3
# print(cube(5))

# avg = lambda x,y,z: x+y+z/3
# print(avg(6,8,10))

# MAP FUNCTION
# syntax(callback_function,collection)
# def square(n):
#     return n**2
# print(square(5))

# l = [1,2,3,4,5]
# for i in map(square, l):
#     print(i)

# for j in map(lambda n:n**2,[1,2,3,4,5]):
#     print(j)

# result = map(lambda x:x**2, [1,2,3,4,5])
# print(list(result))

# l = [1,2,3,4]
# newl = list(map(lambda x: x*2, l))
# print(newl)

# FILTER CONCEPT
# def filter_function(a):
#     return a>3
# l = [1,2,3,4,5,6]
# newl = list(filter(filter_function,l))
# print(newl)