# PATTERN PRINTING
# 1---NO OF ROWS
# 2---NO OF STARS AND SPACE IN FIRST ROWS
# 3---LESS WILL BE STATIC AND MORE DYNAMIC
# 4---INITIALIZE THE LOOPING VAR AND RUN THE LOOP
# 5---CHECK 1ST COLUMN
# 6---IF STARS MOVE 1ST LOOP FOR STAR
# 7---IF STARS MOVE 1ST INNER LOOP FOR SPACE
# 8---FOR UPDATION 1ST CHECK WHETHER IT IS INNER OR CONDITION THEN PERFORM UPDATION

#   *
# solid pattern
# linear condition
# pattern-1
''' *
  * * *
* * * * *
* * * * * * *
'''

'''n = 3
st =1
sp=n-1
i =0
while i<n:
    for i in range(sp):
        print(" ",end=" ")
    for j in range(st):
        print("*",end=" ")
    print()
    st +=2
    sp -=1
    i +=1
'''

# linear condition
# pattern-2
'''
* 
* * 
* * * 
* * 
* 
'''
'''n = 5
st = 1
i = 0
while i<n:
    for j in range(st):
        print("*",end=" ")
    print()
    if i<n//2:
        st+=1
    else:
        st-=1
    i +=1
'''


# * * * * *
#   * * *
#     *
#   * * *
# * *  * * *
# pattern-3
'''n = 5
sp = 0
st = n
i = 0
while i<n:
    for j in range(sp):
        print(" ",end=" ")
    for j in range(st):
        print("*",end=" ")
    print()
    if i<n//2:
        st -=2
        sp+=1
    else:
        st  +=2
        sp-=1
    i +=1
'''

# HOLO PATTERN
'''
* * * * * 
*       * 
*       * 
*       * 
* * * * * 
'''
'''n = int(input())
for i in range(n):
    for j in range(n):
        if i in(0,n-1) or j in(0,n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

# Diagonal pattern
'''
* * * * * * * 
  *       *   
    *   *     
      *       
    *   *     
  *       *   
* * * * * * *
'''
'''n = int(input())
for i in range(n):
    for j in range(n):
        if i in(0,n-1) or i==j or i+j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

# pattern--z
'''n = int(input())
for i in range(n):
     for j in range(n):
         if i in(0,n-1) or i+j==n-1:
             print("*",end=" ")
         else:
            print(" ",end=" ")
     print()
'''

# pattern--y
'''n = int(input())
for i in range(n):
    for j in range(n):
        if (i==j and i<n//2) or i+j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

# pattern hour
'''
* * * * * 
  *   *   
    *     
  *   *   
* * * * * 
'''
'''n = int(input())
for i in range(n):
    for j in range(n):
        if i in(0,n-1) or i==j or i+j==n-1:
                  print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

# pattern print--Y
'''n = int(input())
for i in range(n):
    for j in range(n):
        if  (i==j and i<n//2) or (i+j==n-1 and i<n//2) or (j==n//2 and i>=n//2):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

# pattern print-W
'''n = int(input())
for i in range(n):
    for j in range(n):
        if j in(0,n-1) or (i==j and i>n//2) or (i+j==n-1 and i>=n//2):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
# pattern--1
'''
* * * * * 
* * * * * 
* * * * * 
* * * * * 
* * * * * 
'''
'''n = int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()
'''

# pattern--2
'''
* 
* * 
* * * 
* * * * 
* * * * * 
'''
'''n = int(input())
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
'''

# pattern--3
'''
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 
'''
'''n = 5
for i in range(n):
    for j in range(i+1):
        print(j+1,end=" ")
    print()
'''

# pattern---4
'''n = 5
for i in range(n):
    for j in range(1,i+2):
        print(i+1,end=" ")
    print()
'''
'''
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5
'''
'''n = int(input())
for i in range(n):
    for j in range(1,i+2):
        print(i+1,end=" ")
    print()
'''

# pattern--5
'''n = int(input())
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()
'''