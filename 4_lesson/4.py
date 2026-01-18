numb = 343 ** 5 + 343 ** 4 + 49 ** 6 - 7 ** 13 - 21
ans = set()
while numb > 0:
    ans.add(numb % 7)
    numb //= 7
print(len(ans))
