n = int(input('Enter a number: '))
for i in range(n):
    for j in range(n):
        if (j == 0 or j == n - 1) and i != 0 or (i == 0 or i == n // 2) and (j > 0 and j < n - 1):
            print(i+1, end='')
        else:
            print(' ', end='')
    print()