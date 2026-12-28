import random #модуль для ген случ чисел
def f():
    n = int(input("n: "))
    print(list(range(n))) #делаем список с n
    print([random.randint(0, 10) for _ in range(n)]) #фун из мод выд случ число от 0 до 10
    print([int(x) for x in input().split()]) #строку делим на пробелы и переводим кажд кусок в число и собир список
f()