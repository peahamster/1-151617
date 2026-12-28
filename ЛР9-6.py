def f(a, b):
    d1, d2 = {}, {}  #два словаря
    for c in a.lower().replace(' ', ''): #перебир буквы первой строки
        d1[c] = d1.get(c, 0) + 1  #увел счетчик буквы в 1 словаре
    for c in b.lower().replace(' ', ''):
        d2[c] = d2.get(c, 0) + 1
    return d1 == d2  #если равны=анаграмма

print(f(input(), input()))