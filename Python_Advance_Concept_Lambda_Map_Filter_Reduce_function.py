# PYTHON ADVANCE CONCEPT FILTER LAMBDA AND MAP FUNCTION
#  1---->LAMBDA FUNCTION
# syntax 1---> var = lambda: statement block
# syntax 2---> var = lambda: statement block
# syntax 3---> var = lambda args: tsb if(condition) else fsb

# example--->1
# a = lambda x:x**2
# print(a(5))

# example--->2
# n = lambda n:print('Even') if n % 2 == 0 else print('Odd')
# n(5)

# example--->3
# n = lambda n = int(input('Enter a Number:')) : print('EVEN ') if n % 2 == 0 else print('Odd')
# n()

# example---->4
# def double(x):
#     return x*2

# double = lambda x: x * 2
# print(double(4))

# cube = lambda x: x**3
# print(cube(5))

# avg = lambda x,y,z: x+y+z/3
# print(avg(6,8,10))

# 2---MAP FUNCTION
# syntax(callback_function,collection)

# example--->1
# def square(n):
#     return n**2
# print(square(5))

# example--->2
# l = [1,2,3,4,5]
# for i in map(square, l):
#     print(i)

# example---3
# for j in map(lambda n:n**2,[1,2,3,4,5]):
#     print(j)

# example---4
# result = map(lambda x:x**2, [1,2,3,4,5])
# print(list(result))


# ANONYMOUS FUNCTION TRANSFORMATIONS CONDITIONAL EXPRESSIONS AND MULTIPLE ITERABLE
# EXAMPLE---1
# l = [1,2,3,4]
# newl = list(map(lambda x: x*2, l))
# print(newl)


# PRACTICE QUESTION ON LAMBDA FUNCTION
# EASY
# QN--1 WRITE A LAMBDA FUNCTION SQUARE OF A GIVEN NUMBER
'''square = lambda number:number**2
print(square(5))'''

# QN---2 WRITE A LAMBDA FUNCTION TO CUBE OF A GIVEN NUMBER
'''cube = lambda number:number**3
print(cube(5))
'''

# QN---3 WRITE A LAMBDA FUNCTION TO ADD TWO NUMBER
'''adding_numbers = lambda number1, number2: number1 + number2
print(adding_numbers(10, 20))
'''

# QN---4 WRITE A LAMBDA FUNCTION TO FIND GREATER OF TWO NUMBER
# greater = lambda number1, number2: number1 if number1 > number2 else number2
# print(greater(100, 20))

# INTERMEDIATE
# QN---5 WRITE A LAMBDA FUNCTION TO CHECK WHETHER A NUMBER IS EVEN OR ODD
# odd_even=lambda n = int(input('Enter a Number:')) : print('EVEN ') if n % 2 == 0 else print('ODD')
# odd_even()

# QN---6 WRITE A FUNCTION TO ELIGIBLE TO VOTE (AGE 18 OR ABOVE)
# eligible = lambda age = int(input('Enter age To check Eligible Or Not:')) : print('Eligible') if age >=18 else print('Not Eligible')
# eligible()

# QN---7 WRITE A LAMBDA FUNCTION TO CALCULATE AREA OF RECTANGLE USING LENGTH AND BREADTH
# cal_area = lambda length,breadth: length*breadth
# print(cal_area(10,5))

# QN---8 WRITE A LAMBDA FUNCTION TO CALCULATE SIMPLE INTEREST USING PRINCIPAL RATE AND TIME (FORMULA OF SIMPLE INTEREST  PRINCIPAL*RATE*TIME/100)
# simple_interest = lambda principal,rate,time:principal*rate*time/100
# print(simple_interest(20000,6,90))

# HARD
# QN---9 WRITE A LAMBDA FUNCTION USING ARGS TO CALCULATE SUM OF ANY NUMBER OF ARGUMENTS
# I/P---1234 O/P---10
'''sum_numbers = lambda *args : sum(args)
print(sum_numbers(10, 20))
'''

# QN---10 WRITE A LAMBDA FUNCTION USING A CONDITIONAL EXPRESSION TO CLASSIFY A NUMBER AS POSITIVE,NEGATIVE OR ZERO
'''result = int(input('Enter a Number:'))
expression = lambda n:'Positive' if n > 0 else 'Negative' if n < 0 else 'Zero'
print(expression(result))
'''

# PRACTICE QUESTION ON MAP FUNCTION
# EASY
# QN---1 GIVEN A LIST [1,2,3,4,5] USE MAP FUNCTION CALCULATE SQUARE OF EVERY NUMBER
'''def square(number):
    return number ** 2
l = [1,2,3,4,5]
for i in map(square, l):
     print(i)
'''

# QN---2 GIVEN A LIST [2,4,6,8] USE MAP TO MULTIPLY EVERY NUMBER ELEMENT BY 5
'''def multiply(number):
    return number * 5
mul = [2,4,6,8]
for i in map(multiply, mul):
    print(i)
'''

# QN---3 GIVEN A LIST OF STRING ['10','20','30','40'] CONVERT ALL ELEMENT INTO INTEGER USING MAP()
'''def strings(number):
    return str(number)
num = ['10','20','30','40']
for i in list(map(strings, num)):
    print(i)        
'''

# QN---4 GIVEN A LIST [10,20,30,40] ADD 100 IN ELEMENT USING MAP
'''def add(number):
    return number + 100
num = [10,20,30,40]
for i in map(add, num):
    print(i)
'''

# INTERMEDIATE
# QN---5 GIVEN A LIST OF NUMBERS [1,2,3,4,5,6] CALCULATE CUBE OF EVERY NUMBER USING MAP
'''def cube(number):
    return number ** 3
l = [1,2,3,4,5,6]
for i in map(cube, l):
    print(i)
'''

# QN---6 GIVEN A LIST OF NUMBERS ['rahul','amit','rohan'] COVERT EVERY NAME INTO UPPER CASE USING MAP
'''def uppper(upp):
    return upp.upper()
name =  ['rahul','amit','rohan']
for i in map(uppper, name):
    print(i)
'''

# QN---7 GIVEN A LIST [10,20,30] AND [1,2,3] ADD THEIR CORRESPONDING ELEMENT USING MAP()
'''def addd(number,number1):
    return number + number1
l1 = [10,20,30]
l2 = [1,2,3]
for i in map(addd, l1, l2):
    print(i)
'''

# QN---8 GIVEN A LIST OF TEMP IN CELSIUS [0,10,20,30,40] covert each temp into farehenit
'''def fare(temp):
    return temp * 9/5 + 32
cel = [0,10,20,30,40]
for i in map(fare, cel):
    print(i)
'''

# HARD
# QN----9 GIVEN THREE LIST CONTAINING EMPLOYEE BASIC SALARY ALLOWNACE AND BONUS CALCULATE TOTAL SALARY OF EACH EMPLOYEE
'''basic = [1000,2000,3000]
allownce = [1500,2000,2500]
bonus =[2000,4000,6000]
total_salary = list(map(lambda a,b,c:a+b+c, basic, allownce, bonus))
print(total_salary)
'''

# QN----10 GIVEN A LIST OF WORDS ['python','programing','Developer','Data'] calculate length of each word using map()
'''string = ['python','programing','Developer','Data']
result = list(map(lambda s:len(s), string))
print(result)
'''

# ANONYMOUS FUNCTION TRANSFORMATIONS CONDITIONAL EXPRESSIONS AND MULTIPLE ITERABLE
# EASY
# QN---1 GIVEN A LIST [1,2,3,4,5] AND USE MAP AND LAMBDA FUNCTION TO FIND SQUARE OF A NUMBER
'''l = [1,2,3,4,5]
sqaure = map(lambda n:n**2, l)
print(list(sqaure))
'''

# QN---2 GIVEN A LIST [2,4,6,8] USE MAP AND LAMBDA TO MULTIPLY EVERY NUMBER ELEMENT BY 5
'''l = [2,4,6,8]
mult = map(lambda n:n*5, l)
print(list(mult))
'''

# QN---3 GIVEN A LIST [1,2,3,4,5,6] USE MAP AND LAMBDA TO RETURN EVEN FOR EVEN NUMBER AND ODD FOR ODD NUMBER
'''l = [1,2,3,4,5,6]
even_odd = map(lambda n:print('Even') if n%2==0 else print('odd') , l)
print(list(even_odd))
'''

# QN---4 GIVEN A LIST OF NUMBERS ['RAHUL','AMIT','ROHAN'] COVERT EVERY NAME INTO UPPER CASE USING MAP
'''string = ['hello','python','world']
uppper = map(lambda s: s.upper(), string)
print(list(uppper))
'''

# INTERMEDIATE
# QN---5 GIVEN [10,20,30,40,50] USE MAP AND LAMBDA RETURN PASS IF MARKS ARE 35 OR ABOVE OTHERWISE RETURN FAIL
'''mark = [10,20,30,40,50]
final = map(lambda p:'Pass' if p>=35 else 'Fail', mark)
print(list(final))
'''

# QN---6 GIVEN TWO LIST [2,4,6,8] AND [3,5,7,9] USE MAP AND LAMBDA TO MULTIPLY CORRESPONDING ELEMENT
'''mul1 = [2,4,6,8]
mul2 = [3,5,7,9]
final = map(lambda m,m1:m*m1, mul1, mul2)
print(list(final))
'''

# QN----7 GIVEN TWO LIST [121,144,169,225] USE MAP AND LAMBDA TO CALCULATE SQUARE OF ANY NUMBER
'''sqr = [121,144,169,225]
final = map(lambda m:m**2, sqr)
print(list(final))
'''

# HARD
# QN---8 GIVEN LIST OF NUMBERS [10,-5,0,15,-20,25] USE MAP AND LAMBDA TO CLASSIFY EACH NUMBER BY POSITIVE AND NEGATIVE OR ZERO
'''number = [10,-5,0,15,-20,25]
result = map(lambda n:'Positve' if n>0 else 'Negative' if n<0 else 'zero', number)
print(list(result))
'''

# QN----9 GIVEN THREE CONTAINING EMPLOYEE NAMES BASIC SALARY,BONUS USE MAP AND LAMBDA TO CALCULATE TOTAL SALARY
'''name = ['Lulu','Bulu','Tulu']
basic = [1500,2000,2500]
bonus =[2000,4000,6000]

total_salary = list(map(lambda a,b,c:(a,b+c), name,basic, bonus))
print(total_salary)
'''

# QN----10 GIVEN A LIST ['PYTHON123','JAVA456','DJANG0789',''HTML101'] AND CALCULATE THE NUMBER IN EACH STRING USE MAP AND LAMBDA
'''char = ['PYTHON123','JAVA456','DJANG0789','HTML101']
result = map(lambda s:sum(map(lambda x:int(x) if x.isdigit() else 0,s)),char)
print(list(result))
'''

# 3---FILTER FUNCTION()
# SYNTAX(CALLBACK_FUNCTION,COLLECTION)

# EXAMPLE
# l = [1,2,3,4,5,6,7,8]
# res = filter(lambda x: x % 2 == 0,l)
# print(list(res))

# FILTER FUNCTION QUESTION
# QN---1 FILTER ALL EVEN NUMBER
'''l=[10,15,20,25,30,35,40]
even = filter(lambda n:n%2==0,l)
print(list(even))
'''

# QN---2 FILTER ALL ODD NUMBER
'''odd = [1,2,3,4,5,6,7,8,9]
res = filter(lambda n : n%2!=0,odd)
print(list(res))
'''

# QN---3 FILTER THE NUMBER IS GREATER THAN 50
'''l= [10,60,45,80,60]
greater = filter(lambda n:n>50,l)
print(list(greater))
'''

# QN---4 POSITIVE NUMBER
'''a = [-10,20,-5,30,0,-15,45]
res = filter(lambda n: n > 0,a)
print(list(res))
'''

# QN---5 FILTER THE RECORDS Names starting with A
'''l = ['Amit','Rohan','Akash']
res = filter(lambda n: n.startswith('A'),l)
print(list(res))
'''

# QN---6 FILTER THE COLLECTION IT IS DIVISIBLE BY 5
'''l = [10,20,30,40,43,31]
res = filter(lambda n:n%5==0,l)
print(list(res))
'''

# QN---7 FILTER THE RECORDS THE LENGTH OF THE STRING IS GREATER THAN 5
'''l = ['Amit','Rahula','Priyanshu']
res = filter(lambda n:len(n)>5 ,l)
print(list(res))
'''

# QN---8 FILTER THE NUMBER IS BETWEEN 10 AND 50
'''l = [5,10,20,30,40,43,50,60]
res = filter(lambda n:10<= n <=50,l)
print(list(res))
'''

# QN---9 FILTER THE NAME ENDS WITH  'a'
# I/P--['riya','Amit','Priya']
# O/P---['riya','Priya']
'''name = ['Riya','Amit','Priya','Priyanshu']
res = filter(lambda n:n.endswith('a'),name)
print(list(res))
'''

# QN---10 DIVISIBLE BY BOTH 2 AND 3
# [6,10,12,15,18]
# [6,12,18]
'''number = [6,10,12,15,18]
res = filter(lambda n:n%2==0 and n%3==0,number)
print(list(res))
'''

# REDUCE FUNCTION
# syntax
# from functools import reduce
# reduce(callback_function,collection)
from functools import reduce
from math import gcd

# SOME QUESTION ON REDUCE FUNCTION
# QN---1 product of addition elements
# print(reduce(lambda x,y:x+y,[5,15,25,50,35,60]))

# QN---2 product of all elements
# print(reduce(lambda x,y:x*y,[1,2,3,4,5]))

# QN---3 QUESTION FIND MAX NUMBER USING REDUCE
# print(reduce(lambda x,y:x if x> y else y,[10,20,30,40]))

# QN---4  FIND MINIMUM THE VALUE [45,12,35,75]
# print(reduce(lambda a,b:a if a<b else b,[45,12,35,75] ))

# QN----5 CONCATENATE ['python','is','easy'] O/P--->'python is easy'
# print(reduce(lambda x,y:x +" "+y,['Python','is','easy']))

# QN---6 FIND SUM OF SQUARE OF ALL NUMBER O/P--->55
# print(reduce(lambda x,y:x+y**2,[1,2,3,4,5]))

# QN---7 FIND SECOND LARGEST,GREATEST NUMBER O/P---4
''' NOT COMPLETED THIS QUESTION '''
# print(reduce(lambda x,y:,[1,2,3,4,5]))

# QN---8 CONVERT LIST INTO SINGLE NUMBER O/P---12345
# print(reduce(lambda x,y:x * 10+y,[1,2,3,4,5]))

# QN---9 COUNT TOTAL CHARACTER IN I/P-->['PYTHON','JAVA','SQL'] O/P--->13
'''l = ['PYTHON','JAVA','SQL']
res = reduce(lambda x,y:x + len(y),l,0)
print((res))
'''

# QN---10 FIND THE GREATEST COMMON DIVISIOR OF ALL NUMBERS I/P--->[12,18,24] O/P-->6
# print(reduce(lambda x,y:gcd(x,y),[12,18,24]))



