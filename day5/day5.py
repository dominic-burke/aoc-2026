import re
import itertools

lines = open("input", "r").readlines()

def extract_number(token, prefix):
    for i in range(len(token)):
        if i < len(prefix) and token[i] == prefix[i]:
            continue
        elif token[i].isdigit():
            return int(token[i])
    return 0

def parse_commands(line):
    commands = []
    for token in line.strip().split(' '):
        if token.startswith('[*'):
            num = extract_number(token, '[*')
            commands.append(lambda x, num=num: x * num)
        elif token.startswith('[/'):
            num = extract_number(token, '[/')
            commands.append(lambda x, num=num: x // num)
        elif '->' in token:
            numbers = re.findall(r'\d', token)
            first_num = numbers[0]
            second_num = numbers[1]
            commands.append(lambda x, first_num=first_num, second_num=second_num: 
                            int(re.sub(str(first_num), str(second_num), str(x))))
        elif token == '[oct]':
            commands.append(lambda x: int(f"{x:o}"))
        elif token == '[bksp]':
            commands.append(lambda x: x // 10)
        else:
            num = extract_number(token, '[')
            commands.append(lambda x, num=num: (x * 10) + num)
    return commands

def solve(part=1):
    l = lines[0].strip()
    commands = parse_commands(l)
    if part == 1:
        distinct = set()
        for i in range(0, 4):
            result = list(itertools.product(commands, repeat=i))
            for j in result:
                num = 0
                for fn in j:
                    num = fn(num)
                if num not in distinct:
                    distinct.add(num)

        return sum(distinct)

    elif part == 2:
        # DFS
        distinct = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for c in commands:
                new_val = c(v)
                if new_val < 10000 and new_val not in distinct:
                    distinct.add(new_val) 
                    stack.append(new_val)

        return sum(distinct)

    return 0
def main():
    print(solve())
    print(solve(2))

main()
