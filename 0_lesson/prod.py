with open('mama.txt') as file:
    lines = [line.strip() for line in file.readlines()]
    lines_math = [list(map(lambda x: int(x), pair.split())) for pair in lines]

    print(lines_math)
    lines_sum = [sum(pair) for pair in lines_math]
    print(lines_sum)
