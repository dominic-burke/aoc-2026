from functools import reduce


def puzzle(desc):
    map = {}

    with open("input.txt", "r") as f:
        lines = f.readlines()
        for l in lines:
            i = int(l)
            if map.get(i) is None:
                map[i] = 1
            else:
                map[i] += 1

        sorted_map = dict(sorted(map.items(), key=lambda x: x[1], reverse=desc))
        print(reduce(lambda acc, x: acc * x, list(sorted_map.keys())[:3]))

def main():
    print("Part 1: ")
    puzzle(True)
    print("Part 2: ")
    puzzle(False)

main()