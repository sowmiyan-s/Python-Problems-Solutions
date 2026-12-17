a = [1,2,3,4,5,6,7,8,9]
max_1 = a[0]
max_2 = a[0]
for i in a:
    if i > max_1:
        max_2 = max_1
        max_1 = i
    elif i > max_2 and i!=max_1:
        max_2 = i
print("Max 2 : ", max_2)