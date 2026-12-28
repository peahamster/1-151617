import numpy as np

a = float(input("a="))
b = float(input("b="))
n = int(input("n="))
arr = np.random.uniform(a, b, n)  #массив случ дробных знач
x = float(input("x="))  #число, к которому ищем ближайшее
def f(arr_in, x_in):  #функция получает массив и число, возвращает ближайшее значение
    return arr_in[np.argmin(np.abs(arr_in - x_in))]  # первый элемент с мин разницей
# abs() — модуль разницы; argmin() — индекс минимальной разницы; по нему берём элемент
print(f(arr, x))