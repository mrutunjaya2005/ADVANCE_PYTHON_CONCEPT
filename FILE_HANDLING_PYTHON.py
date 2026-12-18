# FILE HANDLING IN PYTHON
# WORKING WITH TEXT FILE
# WRITE(W)
'''with open('file1.txt','w') as a:
    a.write('This is file handling\n')
    a.writelines(['Apple is good\n','Newton is not\n'])
'''

# READ(r)
'''with open('file1.txt','r') as a:
    # print(a.read())
    # print(a.readline())
    # print(a.readlines())
    # b = a.readlines()
    # print(len(b))
    # print(b[1])
'''

# append
'''
with open('file1.txt','a') as a:
    a.write('This is file append')

with open('file1.txt','w') as a:
    a.write('This is file handling\n')
with open('file1.txt','a') as a:
    a.writelines('THE FILE IS APPEND\n')
with open('file1.txt','w') as a:
      a.writelines(['THE MY NAME IS MRUTUNJAYA MISHRA\n','I AM PURSUING MCA FROM REC\n','AND MY FIELD IS PYTHON FULL STACK\n'])
'''

# WORKING WITH CSV FILE
# writer
import csv
'''with open('file2.csv','w') as a:
    b = csv.writer(a)
    b.writerow(['Name','Age'])
    b.writerows([['CSK',20],['MI',45],['RCB',2]])
'''


'''with open('file2.csv','r') as a:
    b = csv.reader(a)
    # print(list(b))
    print([i for i in b if i!=[]])
with open('file2.csv','a') as a:
    b=csv.writer(a)
    b.writerow(['D',20])
with open('file2.csv','w') as a:
    b=csv.writer(a)
    b.writerow(['D',30])
'''
# PARSING TECHNIQUE
'''import json
data = {'Name':'Jaikant sikre','Class':10}
b = json.dumps(data)
print(type(data),data)
print(type(b),b)

with open('file1.txt','w')as a:
    a = a.write(b)
with open('file1.txt','r')as a:
    a = a.read()
    print(type(a),a)
    b = json.loads(a)
    print(type(b),b)
'''

# PICKLE TECHNIQUE
'''import pickle
data = {'Name':'Jaikant sikre','Class':10}
b = pickle.dumps(data)
print(type(data),data)
print(type(b),b)

with open('file1.txt','wb')as a:
    a = a.write(b)
with open('file1.txt','rb')as a:
    a = a.read()
    print(type(a),a)
    b = pickle.loads(a)
    print(type(b),b)
'''
