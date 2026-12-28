def f(t):
    w = t.lower().split()
    d = {}  #созд словарь для подсчёта частот слов
    for x in w: #перебираем каждое слово
        d[x] = d.get(x, 0) + 1  #подсчёт, get - возвр 0, если слово нет в словаре

    mx = max(d.values())  #макс частота, values - метод словра, кот возвр все знач его
    mn = min(d.values())  #мин частота
    ln = max(len(x) for x in d)  #макс длина

    return (len(d),  #кол-во различных слов
            [x for x in d if len(x) == ln],  #список самых длинных
            [x for x in d if d[x] == mx],  #самые частые
            [x for x in d if d[x] == mn],  #самые редкие
            sorted(d, key=lambda x: (-d[x], x)))  #сорт по ключу словарь d, по убыванию частоты

t = input()
a, b, c, e, g = f(t)
print(a, b, c, e, g)