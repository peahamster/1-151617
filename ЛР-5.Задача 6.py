n = int(input())
a = None
count = 0

for _ in range(n):
    t = int(input())
    if a is None or t < a:
        a = t
        count = 1
    elif t == a:
        count += 1
print(count)