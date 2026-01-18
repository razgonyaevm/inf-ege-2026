numb = 3 * 4 ** 38 + 2 * 4 ** 23 + 4 ** 20 + 3 * 4 ** 5 + 2 * 4 ** 4 + 1
ans = 0
while numb > 0:
    if numb % 16 == 0:
        ans += 1
    numb //= 16
print(ans)
