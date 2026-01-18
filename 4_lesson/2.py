numb = 4 + 13 * 31 + 13 * 31 ** 2 + 17 * 31 ** 4 + 14 * 31 ** 5 + 4 * 31 ** 6
for x in range(31):
    res = numb + 2 * x * 31 ** 3
    if res % 17 == 0:
        print(res // 17)
