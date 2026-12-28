import random
def f4_1(lst):
    for i in range(len(lst)):
        if lst[i] == 0: #если тек элемент = 0
            lst[i] = random.randint(-10, -1) #замен его на случ целое

def f4_2(lst):
    for i in range(len(lst)):
        if lst[i] != 0 and lst[i] % 2 == 0:
            lst[i] = -lst[i]