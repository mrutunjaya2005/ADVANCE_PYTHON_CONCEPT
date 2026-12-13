# QUESTION---8
# STRING TO INTEGER
# I/P--"42" O/P-->42
# I/P--"  -42" O/P--->-42
# I/P--->"491 WITH WORDS" O/P--->491
'''n = eval(input('Enter a Number:'))
n = n.strip()
sign = 1
out = 0
if n[0] == "-" or n[0] == "+":
    if n[0] == "-":
        sign = -1
        n = n[1:]
for char in n:
    if not char.isdigit():
        break
    out = out * 10 + int(char)
out = out * sign
print(out)
'''

# LEET CODE QUESTION---11 CONTAINER WITH MOST WATER
# EX--1 I/P--[1,8,6,2,5,4,8,3,7] O/P--49
# EX--2 I/P--[2,5,3,6,7,1] O/P---15
'''container = eval(input('Enter a Number:'))
left = 0
right = len(container) - 1
max_water = 0
while left < right:
    width = right -left
    h = min(container[left], container[right])
    area = width * h
    max_water = max(max_water, area)
    if container[left] < container[right]:
                left += 1
    else:
          right -= 1
print(max_water)
'''

# LEET CODE QUESTION---10 REGULAR EXPRESSION MATCHING
# EX--1 I/P S:"aa" P:'a' O/P:False
# EX--2 I/P S:'aa' p:'a*' O/P:True
# EX--3 I/P S:'bab' p:'.*' O/P:False
'''string = input('Enter a String:')
pattern = input('Enter a Pattern:')
matrix = [[None] * (len(string)+1) for _ in range(len(string) + 1)]
def dp(i,j):
    if matrix[i][j] is not None:
        return matrix[i][j]
    if j == len(string):
        return i == len(string)
    if i == len(string):
        if (len(string) - j) % 2 == 1:
            return False
        for k in range(j + 1,len(string),2):
            if pattern[k] !="*":
                return False
        return True
    match = string[i] == pattern[j] or pattern[i] == '.'
    if j <len(string)-1 and pattern[j+1] == "*":
        result = dp(i,j+2) or (match and dp(i + 1,j))
    else:
        result = match and dp(i + 1,j + 1)
    matrix[i][j] = result
    return result
print(dp(0,0))
'''

# LEET CODE QUESTION---12 INTEGER TO ROMAN
# EX--1 I/P NUM = 374 O/P:'CCCLXXIV'
# EX--2 I/P NUM = 58 O/P:'LVIII'
'''num = int(input('Enter a Number:'))
values = [1000,900,500,400,100,90,50,40,10,9,5,4,1]
symbol = ['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
out = ""
for i in range(len(values)):
    while num >= values[i]:
        out += symbol[i]
        num -= values[i]
print(out)
'''