arr = list(map(int,input().split()))
target = int(input())
ans = True
for i in range(0,len(arr)-1):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j] == target:
            print(i,j)
            ans = False
if ans :
    print("No Target Values")
