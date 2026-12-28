def f():
    n = int(input("n: "))
    print([i * 11 for i in range(1, n + 1)]) #цикл от 1 до n
    print([a for b in [[1, 10], [2, 20], [3, 30]] for a in b]) #двойной цикл, а- берет 1,10; 2,20; b-1;10
    print([[i, i * 10] for i in range(1, n + 1)]) #созд список из списков
    print([x ** 2 if x % 2 == 0 else x + 2 for x in range(1, 21)]) #четность
f()