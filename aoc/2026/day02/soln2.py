COLOURS = "roygbv"
COLOUR_INDEX = {
    char: index
    for index, char in enumerate(COLOURS)
}


def solve(program: str) -> int:
    freqs = [0] * len(COLOURS)
    for c in program:
        freqs[COLOURS.index(c)] += 1

    ans = freqs[0] * len(COLOURS)
    skips = 0
    for freq in freqs[-1:0:-1]:
        if freq == 0:
            skips += 1
            continue

        ans += freq * len(COLOURS) - 1 - skips
        skips = 0

    return ans


def main():
    #filename = "test2.txt"
    filename = "input.txt"
    with open(filename, "r") as f:
        for i, line in enumerate(f):
            program = line.strip()
            print(f"{i + 1}: {solve(program)}")


if __name__ == "__main__":
    main()
