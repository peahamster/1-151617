import numpy as np

a = float(input("a="))  #нижняя граница диапазона
b = float(input("b="))  #верхняя граница диапазона
N = int(input("N="))  #число строк
M = int(input("M="))  #число столбцов
mat = np.random.uniform(a, b, (N, M))  #матрица NxM
mat = mat - mat.mean(axis=1, keepdims=True)
#1)mean=средн арифм эл, axis=1-идти вправо по столбцам, keepdims=True — сохранить размерность
i = int(input("i="))  #номер первой строки
j = int(input("j="))  #номер второй строки
mat[[i, j]] = mat[[j, i]]  #2)меняем строки i и j местами
mat = mat.reshape(M, N)  #3)меняем форму NxM на MxN
flat = mat.ravel()  #ravel= сделай одномерный массив
print(mat, flat)