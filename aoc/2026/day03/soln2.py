def solve(grid: list[list[bool]]):
    points = []
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell:
                points.append((i, j))

    m, n = len(grid), len(grid[0])
    count = 0
    for (i1, j1) in points:
        for (i2, j2) in points:
            if i1 == i2 and j1 == j2:
                continue
            row_delta = i2 - i1
            col_delta = j2 - j1
            valid = True
            for i, j in [(i1 + col_delta, j1 - row_delta), (i2 + col_delta, j2 - row_delta)]:
                if i < 0 or i >= m or j < 0 or j >= n or not grid[i][j]:
                    valid = False
                    break
            if valid:
                count += 1

    # Divide by 4 since we quadruple count the same square
    return count // 4


def main():
    #filename = "test2.txt"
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
