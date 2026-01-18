numb1 = int('88040', 9)
numb2 = int('70440', 11)

numb = numb1 + numb2

for x in range(9):
    for y in range(9):
        res = numb + int(str(x) + '0' + str(y), 9) + int(str(x) + '00' + str(y), 11)
        if res % 61 == 0:
            print(res // 61)
            break
    else:
        continue
    break

