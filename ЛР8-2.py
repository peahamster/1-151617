def f2(lst, c):
    count = sum([1 for x in lst if x < c]) #создает список из единиц, для тех x, которые меньше c

    sum_abs = sum([x if x >= 0 else -x for x in lst]) #создает список модулей
    return count, sum_abs