n = int(input())

for nominal in [64, 32, 16, 8, 4, 2, 1]:
    count = n // nominal
    if count > 0:
        print(f"{nominal} — {count}")
        n %= nominal