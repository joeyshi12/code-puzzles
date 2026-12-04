def solve(grid: list[list[bool]]):
    m, n = len(grid), len(grid[0])

    ans = 0
    for i in range(m - 1):
        for j in range(n - 1):
            if not grid[i][j]:
                continue
            for l in range(1, min(m - i, n - j)):
                if grid[i][j + l] and grid[i + l][j] and grid[i + l][j + l]:
                    ans += 1

    return ans


def main():
    #filename = "test1.txt"
    filename = "input.txt"
    with open(filename, "r") as f:
        it = 1
        grid = []
        for line in f:
            if line.isspace():
                print(f"{it}: {solve(grid)}")
                grid = []
                it += 1
                continue

            row = [c == "#" for c in line.strip()]
            grid.append(row)

        print(f"{it}: {solve(grid)}")


if __name__ == "__main__":
    main()
