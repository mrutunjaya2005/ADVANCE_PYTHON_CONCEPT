# EXCEPTION HANDLING IN
# TYPE OF EXCEPTION HANDLING
# 1---BUILT-IN EXCEPTION
# 2---USER DEFINED EXCEPTION
'''a = 10
b= 0
print(a/b)
'''
# TYPE OF BUILT-IN EXCEPTION
# (I)---->SPECIFIC EXCEPTION HANDLING
'''try:
    # a = input('Enter a number')
    # b = int(a)
    # print(b)
    # a = 10
    # b = 0
    # print(a/b)
except ZeroDivisionError:
    print('Handle zerodivisionerror')
except ValueError:
    print('Handle value error')
'''

# (II)---->GENERIC EXCEPTION handling
'''try:
    a = int(input('Enter a number'))
    b = int(a)
    print(b)
except Exception as e:
    print(e,'Handled')
'''

# KEYWORD EXCEPTION
'''try:
    while True:
        print('Virat')
except Exception as e:
    print(e,'handled')
'''

# (III)---->DEFAULT  EXCEPTION HANDLING
'''try:
    while True:
        print('Messi')
except:
     print('Handled')
'''

# 3---USER DEFINED EXCEPTION HANDLING
'''class MyError(Exception):
    pass
prod = int(input('Enter a number:'))
if prod <=0:
    raise MyError('out of stock')
else:
    print('You can buy')
'''

# 2---CUSTOM  EXCEPTION HANDLING
'''prod = int(input('Enter a number:'))
if prod <=0:
    raise ValueError('out of stock')
else:
    print('You can buy')
'''

# ELSE
# FINALLY
'''try:
    a = int(input('Enter a number:'))
    b = int(input('Enter a number:'))
    print(a/b)
except:
    print('Error occured')
else:
    print('No Exception Occured')
finally:
    print('Exception completed')
'''



