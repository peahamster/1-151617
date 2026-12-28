def f6(lst):
    left = 0
    right = len(lst) - 1

    while left <= right: #пока указатели не встретились
        if lst[left] > 0: #если стоит полож число — оставляем
            left += 1  #двигаем левый указатель дальше

        elif lst[right] <= 0: #оставляем как есть
            right -= 1

        else: #если слева неположит, а справа положит — меняем местами
            lst[left], lst[right] = lst[right], lst[left]
            left += 1
            right -= 1