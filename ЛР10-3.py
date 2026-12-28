import numpy as np

a = float(input("a="))  #нижняя граница диапазона
b = float(input("b="))  #верхняя граница диапазона
n = int(input("n="))  #размер массива
arr = np.random.uniform(a, b, n)  #ген n случ дробн чисел [a; b)
print(arr.max(), arr.min())  #наход макс и миный эл без циклов
arr[np.argmax(arr)] = -1  #argmax()-даёт инд перв макс элемента; по этому инд ставим -1
arr = np.sort(arr)[::-1]  #сорт по убыванию,
print(arr)