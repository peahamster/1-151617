import random
def f():
    name=[f"Абитуриент_{i}" for i in range(15)] #созд список имен
    x = [[random.randint(150, 300), i, name[i]] for i in range(15)] #созд список,случ ген[сумма баллов, индекс, фио]
    x.sort(reverse=True) #cорт по убыванию баллов
    for a in x[:10]: #берем первые 10 эл
        print(f"Индекс: {a[1]}: {a[2]}") #выводим топ-10
f()