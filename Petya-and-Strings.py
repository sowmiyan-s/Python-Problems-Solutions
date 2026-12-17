str1 = input()
str2 = input()
ans = 0


for i in range(len(str1)):
    if ord(str1[i])!=ord(str2[i]):
        if ord(str1[i])<ord(str2[i]):
            ans = -1
        elif ord(str1[i])>ord(str2[i]):
            ans = 1
print(ans)
        

