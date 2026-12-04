COLOURS = "roygbv"
COLOUR_INDEX = {
    char: index
    for index, char in enumerate(COLOURS)
}


def solve(program: str) -> int:
    ans = 0
    curr_index = 0
    for c in program:
        index = COLOUR_INDEX[c]
        if curr_index < index:
            ans += index - curr_index
        else:
            ans += (len(COLOURS) - curr_index) + index
        curr_index = index
    return ans


def main():
    #filename = "test1.txt"
    filename = "input.txt"
    with open(filename, "r") as f:
        for i, line in enumerate(f):
            program = line.strip()
            print(f"{i + 1}: {solve(program)}")


if __name__ == "__main__":
    main()
