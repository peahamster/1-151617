import numpy as np

m1 = np.random.randint(0, 100, (12, 12))
m2 = np.random.rand(3, 3, 2)  #случ дроб от 0 до 1
m3 = np.ones((5, 5), dtype=int)  #ones-массив заполн един
m3[0, :] = m3[-1, :] = m3[:, 0] = m3[:, -1] = 0
#перв строка(инд 0)=0(:-все); все строки(:)-первый столбец(инд 0)
m4 = np.zeros((5, 5), dtype=int)
m4[np.arange(4), np.arange(1, 5)] = [1, 2, 3, 4]
#arange(4)-эт номера строк, np.arange(1, 5)-номера столбцов
m5 = np.tile(np.array([[0, 1], [1, 0]]), (4, 4))
#tile-повт 4х4 раза и получ шахматка 8х8
print(m1, m2, m3, m4, m5)