ORDER = "roygbv"

def get_lenght(char: str, pos: int):
    current_pos = pos + 1
    if(current_pos == len(ORDER)):
        current_pos = 0
    length = 1
    while(ORDER[current_pos] != char):
        current_pos+=1
        length+=1
        if(current_pos == len(ORDER)):
            current_pos = 0
    return length

def part1(code: str):
    pos = 0
    current_pos_obj = 0
    travel_points = 0
    temp_travel = 0
    while(len(code) != current_pos_obj):
        pos += 1
        temp_travel += 1
        if(pos == len(ORDER)):
            pos = 0
        if(ORDER[pos] == code[current_pos_obj]):
            current_pos_obj+=1
            travel_points += temp_travel
            temp_travel = 0
    return travel_points

def part2(code: str):
    available_chars = list(code)
    pos = 0
    points = 0
    while(len(available_chars)):
        biggest = 0
        current_char = ""
        for char in available_chars:
            l = get_lenght(char, pos)
            if(l > biggest):
                current_char = char
                biggest = l
        pos = list(ORDER).index(current_char)
        points += biggest
        available_chars.remove(current_char)
    return points


if __name__ == "__main__":
    chars = open("day2/input.txt").readline().strip()
    print(part1(chars))
    print(part2(chars))
