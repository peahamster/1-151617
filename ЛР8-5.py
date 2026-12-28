def f5_1(A, x, k=0):
    for i in range(k, len(A)): #по сипску с к
        if A[i] == x: #сравн
            return i # нашли, возвращаем индекс
    return -1 # не нашли — возвращаем -1

def f5_2(array, element):
    start = 0 #нач списка
    end = len(array) - 1 #прав гран - послед индекс

    while start <= end: #пока гран не пересек
        mid = (start + end) // 2 # середина

        if element == array[mid]: #если эл в серед, это то, что ищем
            return mid #возвр инд
        if element < array[mid]:
            end = mid - 1 #ищем в левой половине
        else:
            start = mid + 1 # ищем в правой половине
    return -1  # не нашли

def f5_3(A):
    for i in range(len(A) - 1): #идём от начала до предпоследнего
        nmin = i #считаем мин текущим эл
        for j in range(i + 1, len(A)):
            if A[j] < A[nmin]: #если нашли меньше тек минимума эл
                nmin = j #запоминаем индекс
        A[i], A[nmin] = A[nmin], A[i]  #меняем местами

import random
def QuickSort(A, l, r):
    if l >= r: #если границы сошлись — сортировать нечего
        return
    else:
        q = random.choice(A[l:r + 1])  #функция, кот выбир один случайный элемент из последовательности
        i = l #указ слева — начинает с левой границы
        j = r
        while i <= j: #пока указ не сошлись
            while A[i] < q:
                i += 1 #двиг лев указ вправо
            while A[j] > q:
                j -= 1
            if i <= j: #если указ не разошлись
                A[i], A[j] = A[j], A[i] #меняем местами эл
                i += 1
                j -= 1

        QuickSort(A, l, j) #левая часть
        QuickSort(A, i, r) #правая часть

def f5_4(A):
    return QuickSort(A, 0, len(A) - 1) #выз премен для всего списка