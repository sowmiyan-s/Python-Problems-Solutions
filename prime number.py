a=int(input("enter a number"))


if a <= 1:
    print("not a prime number")
elif a == 2:
    print("prime number")
else:
    for i in range(2, int(a/2)+1):
        if a % i == 0:
            print("not a prime number")
            break
    else:
        print("prime number")