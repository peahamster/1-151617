z = int(input())
a = z * (z + 1) // 2
b = 0
for _ in range(z - 1):
    b += int(input())
print(a - b)