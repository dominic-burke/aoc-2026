import re
lines = open("input", "r").readlines()
lines = [line.strip() for line in lines]

coords = dict()
refs = dict()
line_refs = dict()
for line in lines:
    tokens = line.split(' ')
    pattern = re.compile(r"^[A-Z]+$")
    ids = [t for t in tokens if pattern.search(t)]
    refs[ids[0]] = set(ids[1:])
    line_refs[tokens[0]] = line

def parse_line(line, refs):
    if line is None:
        return
    tokens = line.split(' ')
    if tokens[1] == "is" and tokens[2] == "at":
        ident = tokens[0]
        c = tokens[3].split(',')
        coords[ident] = (int(c[0]) , int(c[1]))
    elif tokens[1] == "is" and tokens[3] == "from":
        lookup = tokens[4]
        if coords.get(lookup) is None:
            if line_refs.get(lookup) is None:
                return
            parse_line(line_refs[lookup], refs)
        c = tokens[2].split(',')
        offset = (int(c[0]), int(c[1]))
        if coords.get(lookup) is None:
            return
        coords[tokens[0]] = (coords[lookup][0] + offset[0], coords[lookup][1] + offset[1])
    elif tokens[1] == "is" and tokens[2] == "between":
        lookups = [tokens[3], tokens[5]]
        for l in lookups:
            if coords.get(l) is None:
                if line_refs.get(l) is None:
                    return
                parse_line(line_refs.get(l), refs)
        if coords.get(tokens[3]) is None or coords.get(tokens[5]) is None:
            return
        max_coords = max(coords[tokens[3]], coords[tokens[5]])
        min_coords = min(coords[tokens[3]], coords[tokens[5]])

        coords[tokens[0]] = ((max_coords[0] - min_coords[0]) // 2 + min_coords[0], (max_coords[1] - min_coords[1]) // 2 + min_coords[1])
            

def part1():
    for line in lines:
        parse_line(line, refs)

    return coords['SHOVEL']

def main():
    print(part1())

main()
