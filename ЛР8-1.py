def f1_1(lst, c):
    count = 0
    for x in lst:
        if x < c:
            count += 1
    return count #созд перемен-счётчик, зап цикл, скок элементов меньше с

def f1_2(lst):
    q = 0
    for x in lst:
        if x < 0:
            q += -x #прибавляем к сумме с противоположным знаком
        else:
            q += x #иначе просто прибавляем как есть
    return q

def f1_3(lst):
    product = 1
    a = False #изначально ни одного нечетного
    for i in range(len(lst)):
        if i % 2 == 1:
            product *= lst[i] #умножаем произведение на эл с этим индексом
            a = True #нашли нечетный инд
    return product if a else 0  #если таких нет, возвращаем 0