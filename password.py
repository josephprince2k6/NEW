s=input("ENTER THE PASSWORD ")
l=len(s)
space=False
num=False
upper=False
low=False
sym=False
j=0
for ch in s:
    if ch >='A' and ch <='Z':
        upper=True
    elif ch <='a' and ch <='z':
        low=True
    elif ch==' ':
        space=True
    elif ch >= '0' and ch <= '9':
        num=True
    else:
        sym=True
if l>=8 and upper and low and sym and not space :
    print("strong")
else:
    print("weak")

if s[0].isalpha():
    print("NO PROBLEM ")
else:
    print("FIRST LETTER MUST BE ALPHABET")
for i in s:
    if j==i:
        print("NOT POSSIBLE ")
    else:
        j=i