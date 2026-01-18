numb = 8 + 10 * 39 + 5 * 39 ** 3 + 9 * 39 ** 4 + 6 * 39 ** 5
for x in range(39):
    res = numb + 2 * x * 39 ** 2
    if res % 14 == 0:
        print(res // 14)
        break

