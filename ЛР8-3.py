def f3_1(lst):
    if not lst:
        return 0 #проверка на пустой список
    max_val = lst[0] #за макс 1эл
    max_idx = 0  #индекс макс пока 0

    for i in range(1, len(lst)):
        if lst[i] > max_val:
            max_val = lst[i] #запомин новое макс знач
            max_idx = i #и запомин его индекс

    total = 0 #перемен для суммы
    for i in range(max_idx + 1, len(lst)): #идем по эл после найденного максимума
        total += lst[i] #прибавляем каждый такой элемент к сумме
    return total #возвращаем сумму


def f3_2(lst):
    a = []
    for i in range(len(lst)):
        if lst[i] < 0: #если число отриц, запомин инд
            a.append(i) #метод "нов эл в кон списка"
    if len(a) < 2: #если отриц чисел меньше двух, предпоследнего нет
        return 0
    predpos_idx = a[-2] #берем предпоследний индекс

    product = 1
    for i in range(predpos_idx + 1, len(lst)): #идем по эл, которые стоят правее найденного индекса
        product *= lst[i]
    return product #если элементы справа были — возвращаем произведение, иначе 0