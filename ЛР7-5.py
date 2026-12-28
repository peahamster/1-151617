import random
def f():
    lst = [random.randint(0, 10) for _ in range(10)]
    print(min(lst), lst.index(min(lst)))  #мин число и позиц этого числа в списке
    print(max(lst), lst.index(max(lst)))  #макс число и позиц этого числа в списке
    print(len(lst))  #количество эл в списке
    print({x: lst.count(x) for x in lst})  #создаем словарь, скок раз встретился х в списке
f()