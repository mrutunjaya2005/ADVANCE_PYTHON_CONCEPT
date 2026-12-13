def val_un(s):
    if '_' in s:
        return True
    else:
        return False
print(val_un('virat_masterrunchess'))
def val_pw(s):
    if len(s)>=8:
        u,l,d,sc=0,0,0,0
        for i in s:
            if i.isupper():
                u+=1
            elif i.islower():
                l+=1
            elif i.isdigit():
                d+=1
            else:
                sc+=1
        if u>0 and l>0 and d>0 and sc>0:
            return True
        else:
            return False
    else:
        return 'Length is shorter than 8'
print(val_pw('Virat@12'))

# MAGIC METHODS
# 1---__name__
# 2---__main__
'''if __name__== '__main__':

     a = 100
     print(a)
'''
