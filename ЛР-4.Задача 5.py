m = int(input())
d = int(input())
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if m < 1 or m > 12 or d < 1 or d > days[m - 1]:
    print(-1)
else:
    a = days[m - 1] - d
    for i in range(m, 12):
        a += days[i]
    print(a)