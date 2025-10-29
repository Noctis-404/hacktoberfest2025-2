a = int(input())
b = int(input())

for num in range(a, b + 1):
    if num > 1:
        s = 0
        for i in range(1, num):
            if num % i == 0:
                s += i
        if s == num:
            print(num, end=" ")
