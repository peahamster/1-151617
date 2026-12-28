import numpy as np

a = float(input("a="))
b = float(input("b="))
n = int(input("n="))
arr = np.random.uniform(a, b, n) #массив случ дробных знач
k = int(input("k="))
def f(arr_in, k_in):
    # функция получает массив и k, возвращает k наибольших
    return np.sort(arr_in)[::-1][:k_in]  # сортируем по убыванию и берём первые k
print(f(arr, k))