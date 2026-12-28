'''result = eval(input("Enter a list:"))
out = []
for i in result:
    out = out + [i]

print(min(out))
'''

'''calender = int(input("Enter a number:"))
if calender % 4 == 0 and calender % 100 != 0 or calender % 400 == 0:
    print(True)
else:
    print(False)
'''

'''original = input("Enter a string:")
out = " "
for i in original:
    out = out +i[::-1]
if out == original:
    print(False)
else:
    print(True)
'''

'''def lettercombination(digits):
    if not digits:
        phone = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        result = []
        def backtrack(index,path):
            if index == len(digits):
                result.append(" ".join(path))
                return
            letters = phone[digits[index]]
            for ch in letters:
                path.append(ch)
                backtrack(index+1,path)
                path.pop()
        backtrack(0,[])
        return result
'''
