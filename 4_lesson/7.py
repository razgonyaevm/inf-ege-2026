numb = int('104', 9) + int('544', 8)
for x in range(8):
    for y in range(8):
        res = numb + x * 9 ** 4 + y * 9 + x * 8 ** 4 + y * 8 ** 3
        if res % 89 == 0:
            print(res // 89)
            break
    else:
        continue
    break
