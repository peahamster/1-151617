def f(d, c):
    m = {}  #словарь город - область
    for a, b in d.items():  #перебор области а и списки их городов б
        for x in b: m[x] = a  #для кажд города запомин область
    return [m.get(x, '?') for x in c]  #для кажд города возвр обл

d = {}  #области
while True:  #беск цикл ввод областей
    s = input()
    if not s: break
    a, b = s.split(':') #разд по :
    d[a.strip()] = [x.strip() for x in b.split(',')]  #убир пробелы и сохр список городов для обл

c = []  #города для поиска
while True:
    s = input()
    if not s: break
    c.append(s.strip())  #добавляем город в список
for x in f(d, c): print(x)