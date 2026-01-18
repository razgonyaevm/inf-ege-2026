numb = int('88040', 9) + int('70440', 11)
for x in range(9):
    for y in range(9):
        res = numb + x * 9 ** 2 + y + x * 11 ** 3 + y
        if res % 61 == 0:
            print(res // 61)
            break
    else:
        continue
    break
