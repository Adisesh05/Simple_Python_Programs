n = int(input('Enter the number of rows for the Pyramid: '))
for i in range(n):
    if i == 0:
        print(' ' * (n - 1) + '*')
    elif i == n-1:
        print('* ' * n)
    else:
        print(' ' * (n - i - 1) + '*' + ' ' * (2*i - 1) + '*')
