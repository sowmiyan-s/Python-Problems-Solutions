def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_strong_number(n):
    if n <= 0:
        return False

    total = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += factorial(digit)
        temp //= 10

    return total == n


num = int(input("Enter a number: "))

if is_strong_number(num):
    print("Strong Number")
else:
    print("Not a Strong Number")
