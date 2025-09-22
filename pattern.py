n=int((input)("enter the number of patterns"))
s=str((input)("enter the symbol of pattern"))
def pattern(n):
    if(n==0):
        print("")
    else:
        print(s*n)
        return pattern(n-1)
pattern(n)

print(" pattern 2")
i=1
def pattern2(i):
    if(i>n):
        print("")
        return 1
    else:
        print(s*i)
        return pattern2(i+1)
pattern2(i)
 
print(" pattern 3")
i=1
def pattern3(i):
    if(i>n):
        print("")
        return 1
    elif(i==1):
        print(s*n)
        return pattern3(i+1)
    elif(i==n):
        print(s*n)
        return pattern3(i+1)
    else:
        print(s,end="")
        print(" "*(n-2),end="")
        print(s)
        return pattern3(i+1)
pattern3(i)

 
  