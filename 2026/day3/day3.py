def is_inside(map: list[list[str]], point: tuple[int, int]) -> bool:
    if not map or not map[0]:
        return False
    x, y = point
    return 0 <= x < len(map[0]) and 0 <= y < len(map)

def find_square(map: list[list[str]], point:tuple, len):
    x, y = point
    if(map[y][x] != "#"): return False
    if(is_inside(map,(x, y + len)) and map[y + len][x] != "#"): return False
    if(is_inside(map,(x+len, y)) and map[y][x + len] != "#"): return False
    if(is_inside(map,(x+len, y + len)) and map[y + len][x + len] == "#"): return True

def is_hash(grid: list[list[str]], point: tuple[int, int]) -> bool:
    x, y = point
    return is_inside(grid, point) and grid[y][x] == "#"

def find_squares_with_rotation(map: list[list[str]], point:tuple):
    x, y = point
    count = 0
    for dy in range(len(map)):
        for dx in range(1, len(map[dy])):
            p2 = (x + dx, y + dy)
            p3 = (x + dx - dy, y + dy + dx)
            p4 = (x - dy, y + dx)
            if(is_hash(map, p2) and is_hash(map, p3) and is_hash(map, p4)):
                count +=1
    return count


def part1(map: list[list[str]]):
    counter = 0
    for y in range(len(map)):
        for x in range(len(map[y])):
            if(map[y][x] != "#"): continue
            for i in range(1, len(map)):
                if find_square(map, (x,y), i): counter += 1
    print(counter)

def part2(map: list[list[str]]):
    counter = 0
    for y in range(len(map)):
        for x in range(len(map[y])):
            if(map[y][x] != "#"): continue
            counter += find_squares_with_rotation(map, (x, y))
    print(counter)


if __name__ == "__main__":
    txt = open("day3/input.txt")
    map = []
    for y in txt.readlines():
        temp = []
        for x in y.strip():
            temp.append(x)
        map.append(temp)

    part1(map)
    part2(map)
