def f():
    lst = [1, 2, 3, 4, 5, 6, 7, 8]
    k1, k2 = map(int, input("k1 k2: ").split()) #map-применяет int к кадж элементу
    print(lst[k2:] + lst[k1:k2] + lst[:k1]) #берет от k2 до конца+середина+берет начало
f()