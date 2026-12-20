# RECURSION IN PYTHON
# EXAMPLE---1 FACTORIAL OF ANY NUMBER
'''def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)
print(fact(4))
'''

# EXAMPLE---2 FIBONACCI SERIES OF ANY NUMBER
def fibo(n):
    if n == 1 or n == 2:
        return 1
    else:
        return fibo(n - 1) + fibo(n - 2)
print(fibo(5))