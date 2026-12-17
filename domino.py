m = int(input())
n = int(input())
if((m*n)%2!=0):
    print(((m*n)-1)//2)
else:
    print((m*n)//2)