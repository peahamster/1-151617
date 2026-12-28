import numpy as np

a = float(input("a="))
b = float(input("b="))
N = int(input("N="))
M = int(input("M="))
A = np.random.uniform(a, b, (N, M))  #первая матрица NxM
B = np.random.uniform(a, b, (M, N))  #вторая матрица MxN
C = A @ B  #1)@ — матричное умножение
print(C)  #
S = np.random.uniform(a, b, (N, N))  #отдельная квадратная матрица
T = np.random.uniform(a, b, (N, N))  #отдельная квадратная матрица
print(np.diag(S @ T))  #2)diag() извлекает главную диагональ в одномерный массив