numb = 4 ** 16 + 2 ** 36 - 8
ans = 0
while numb > 0:
    ans += numb % 2
    numb //= 2
print(ans)
