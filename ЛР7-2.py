import random
def f():
    lst = [random.randint(0, 10) for _ in range(10)] #созд список
    print(lst[:3])        # первые 3
    print(lst[-1])        # последний
    print(lst[1:5])       # со 2 по 5
    print(sum(lst[2:10])) # сумма с 3 по 9
f()