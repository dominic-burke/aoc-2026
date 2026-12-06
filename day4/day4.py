lines = open("input", "r").readlines()

# returns the colours in a given 
def barcode_n(line):
    lower_bound = max(1, len({c for c in line if c.isalpha()}))
    for i in range(lower_bound, len(line) + 1):
        if all(len({c for c in line[r::i] if c != '?'}) <= 1 for r in range(i)):
            return i

    ret = len(line)
    flag = False
    for j in reversed(range(len(line))):
        if j == 0 or j < lower_bound: 
            return ret 
        for k in reversed(range(len(line))):
            if line[k] != '?' and (line[k % j] != line[k] and line[k % j] != '?'):
                flag = False
                break
            else:
                flag = True
        if j < ret and flag:
            ret = j
        
def part1():
    ret = 0
    for line in lines:
        ret += barcode_n(line.strip())
    return ret

def part2():
    s = []
    for l in lines:
        s += l.strip()
    return barcode_n(s)

def main():
    print("Part 1: ", part1())
    print("Part 2: ", part2())

main()

