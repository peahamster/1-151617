import math

a = float(input())
b = float(input())
c = float(input())
if a == 0:
    if b == 0:
        if c == 0:
            print("Корней нет")
        else:
            print("Корней нет")
    else:
        print(-c / b)
else:
    d = b * b - 4 * a * c
    if d < 0:
        print("Корней нет")
    elif d == 0:
        print(-b / (2 * a))
    else:
        x1 = (-b - math.sqrt(d)) / (2 * a)
        x2 = (-b + math.sqrt(d)) / (2 * a)
        print(x1, x2)