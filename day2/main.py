PATH = "roygbv"

f = open("input.txt", "r")
prog = f.readline().strip()
# Don't want to overshoot the runway
path = PATH * len(prog)

def solve(prog):
    counter = 0
    i = 0
    for instr in prog:
        while i < len(path) - 1:
            i += 1
            if path[i] == instr:
                counter = i
                break
    print(counter)

def part1():
    solve(prog)

def part2():
    hierarchy = PATH[1:] + PATH[:1]
    rank_map = {}
    for i in range(len(hierarchy)):
        rank_map[hierarchy[i]] = i
    sorted_prog = sorted(
        prog,
        key=lambda x: rank_map[x],
        reverse=True
    )
    solve(sorted_prog)

def main():
    part1()
    part2()

main()