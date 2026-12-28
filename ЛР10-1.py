import numpy as np

v1 = np.zeros(10, dtype=int)  #массив был целочисленным
v1[5] = 1  #эл с инд5 зам на 1
v2 = np.arange(15)  #arange-явл аналог команды range, возвр массив
v3 = np.linspace(3, 10, 12)  #1-нач, 2-кон, 3-кол-во,
v4 = np.full(8, 3.2)  #фун присв одно и то же знач
v5 = np.random.randint(12, 43, 10)  #10 случ знач
print(v1, v2, v3, v4, v5)