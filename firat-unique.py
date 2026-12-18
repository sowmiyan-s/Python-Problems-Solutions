str1 = input()
d={}
s = set(str1)
for i in s:
    d[i] = str1.count(i)
for i in str1:
    if d[i]  == 1:
        print(i)
        break