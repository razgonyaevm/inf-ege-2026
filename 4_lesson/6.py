numb = int('8071', 13) + int('30DF', 17)
for x in range(10):
    ans = x * 13 ** 2 + x * 17 ** 2 + numb
    if ans % 197 == 0:
        print(ans // 197)
        break
