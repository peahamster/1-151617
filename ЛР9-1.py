def f(w):
    s = set(w.lower())  #созд множ, где set-убирает дубликаты, a lower - делает нижн регистр
    return s, len(s)

w = input()
s, n = f(w)
print(''.join(sorted(s)), n)