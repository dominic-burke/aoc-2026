f = open("input", "r")
lines = f.readlines()


def check(d, i, j):
    if i < 0 or j < 0:
        return False
    try:
        return d[i][j] == '#'
    except IndexError:
        return False

def part1():
    square_count = 0
    cols_n = len(lines[0]) - 1
    for i in range(len(lines)):
        # assumes that all lines are same len
        for j in range(cols_n):
            if check(lines, i, j):
                for k in range(j + 1, cols_n):
                    if check(lines, i, k):
                        dist = abs(j - k)
                        if (check(lines, i + dist, j) and check(lines, i + dist, k)):
                            square_count += 1
    return square_count

def part2():
    square_count = 0
    cols_n = len(lines[0]) - 1
    for i in range(len(lines)):
        for j in range(cols_n):
            if check(lines, i, j):
                for k in range(i + 1, len(lines)):
                    for l in range(j + 1, cols_n):
                        if check(lines, k, l):
                            row_dist = abs(i - k)
                            col_dist = abs(j - l)
                            if (check(lines, i + col_dist, j - row_dist) and check(lines, k + col_dist, l - row_dist)):
                                square_count += 1
    print(part1() + square_count)
                

def main():
    print(part1())
    part2()

main()