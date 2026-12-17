n = int(input("Enter a number: "))
arr=[]
count = 0

for i in range(n):
    arr2 = list(map(int, input().split()))
    arr.append(arr2)

for i in range(len(arr)):
    if sum(arr[i])>=2:
        count+=1
print(count)

        