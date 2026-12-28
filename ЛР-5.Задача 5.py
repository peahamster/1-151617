import random

a = int(input())
b = int(input())
c = random.randint(a, b)

while True:
    n = int(input())
    if n < c:
        print("Недолет")
    elif n > c:
        print("Перелет")
    else:
        print("Число угадано")
        break