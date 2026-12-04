def min_program_length(code: str) -> int:
    char_to_indices = {}
    for i, c in enumerate(code):
        if c == "?":
            continue
        if c not in char_to_indices:
            char_to_indices[c] = []
        char_to_indices[c].append(i)

    if len(char_to_indices) <= 1:
        return 1

    for l in range(len(char_to_indices), len(code)):
        if _is_valid_program_size(l, char_to_indices):
            return l

    return len(code)


def _is_valid_program_size(l: int,
                           char_to_indices: dict[str, list[int]]) -> bool:
    mod_to_char = {}
    for char, indices in char_to_indices.items():
        for index in indices:
            mod = index % l
            if mod not in mod_to_char:
                mod_to_char[mod] = char
                continue
            if mod_to_char[mod] != char:
                return False
    return True


def main():
    # filename = "test2.txt"
    filename = "input.txt"
    with open(filename, "r") as f:
        code = "".join([line.strip() for line in f])
        print(f"Fewest number of instructions = {min_program_length(code)}")


if __name__ == "__main__":
    main()
