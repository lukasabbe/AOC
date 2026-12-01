def part1():
    txtlines = open("day1/input.txt").read().splitlines()
    countMap = {}
    for line in txtlines:
        if line in countMap:
            countMap[line]+=1
        else:
            countMap[line] = 1
    keys = sorted(countMap.items(), key=lambda item: item[1], reverse=True)[:3]
    print(int(keys[0][0]) * int(keys[1][0])*int(keys[2][0]))

def part2():
    txtlines = open("day1/input.txt").read().splitlines()
    countMap = {}
    for line in txtlines:
        if line in countMap:
            countMap[line]+=1
        else:
            countMap[line] = 1
    keys = sorted(countMap.items(), key=lambda item: item[1])[:3]
    print(int(keys[0][0]) * int(keys[1][0])*int(keys[2][0]))


if __name__ == "__main__":
    part1()
    part2()
