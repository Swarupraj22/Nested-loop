string=input("Enter the string:")
char=input("Enter the character:")
c=0
i=0
while i<len(string):
    if string[i]==char:
        c+=1
    i+=1
print("Count=",c)