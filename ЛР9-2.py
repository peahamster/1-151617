def f(t):
    a = t.split()  #разб строку на 3 слова
    return set(a[0].lower()) == set(a[1].lower()) == set(a[2].lower())  #сравниваем множества
print(f(input()))