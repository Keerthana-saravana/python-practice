n = 5
for i in range(1, 2 * n):
    if i <= n:
        stars = i
    else:
        stars = 2 * n - i
    spaces = 2 * (n - stars)
    print("*" * stars + " " * spaces + "*" * stars)