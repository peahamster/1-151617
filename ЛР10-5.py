import numpy as np

a = int(input("a="))
b = int(input("b="))
n = int(input("n="))
arr = np.random.randint(a, b + 1, n)  #ген n цел чисел
sel = arr[(arr > 4) & (arr % 3 == 0)]  #оставл только эл>4 и..
other = np.random.randint(a, b + 1, n)  #второй массив того же размера
sam = np.sum(arr == other)  #arr == other - дает True/False
#sum() считает число True — совпадения на одинаковых позициях
arr[(arr >= 4) & (arr <= 7)] *= -1
print(sel, sam, arr)