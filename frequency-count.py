str1 = input()
d={}
s = set(str1)
for i in s:
    d[i] = str1.count(i)
for i in d:
    print(i, "-",d[i])