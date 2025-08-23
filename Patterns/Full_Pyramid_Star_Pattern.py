n = int(input('Enter the number of rows for the Pyramid: '))
for i in range(n):
    print(' ' * (n - i - 1) + '*' * (2*i + 1))