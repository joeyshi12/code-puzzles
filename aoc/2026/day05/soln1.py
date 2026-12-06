from collections import deque


def find_reachable(ops: list) -> set[int]:
    visited = {0}
    queue = deque([0])
    for _ in range(3):
        if len(queue) == 0:
            break
        for _ in range(len(queue)):
            curr = queue.popleft()
            for op in ops:
                cand = op(curr)
                if cand in visited:
                    continue
                visited.add(cand)
                queue.append(cand)
    return visited


def append_op(num: int, A: int) -> int:
    return num * 10 + A


def multiply_op(num: int, A: int) -> int:
    return num * A


def divide_op(num: int, A: int) -> int:
    return num // A


def replace_op(num: int, A: int, B: int) -> int:
    A_str = str(A)
    B_str = str(B)
    result_str = "".join(B_str if c == A_str else c for c in str(num))
    return int(result_str)


def octal_op(num: int) -> int:
    if num == 0:
        return 0
    digits = []
    while num > 0:
        digits.append(str(num % 8))
        num //= 8
    return int("".join(reversed(digits)))


def backspace_op(num: int) -> int:
    return num // 10


def to_operation(expr: str):
    if expr.isdigit():
        A = int(expr)
        return lambda num: append_op(num, A)
    elif expr[0] == "*":
        A = int(expr[1:])
        return lambda num: multiply_op(num, A)
    elif expr[0] == "/":
        A = int(expr[1:])
        return lambda num: divide_op(num, A)
    elif "->" in expr:
        A, B = [int(item) for item in expr.split("->")]
        return lambda num: replace_op(num, A, B)
    elif expr == "oct":
        return octal_op
    elif expr == "bksp":
        return backspace_op
    else:
        raise Exception(f"Invalid operation {expr}")


def main():
    # Test operations
    assert append_op(0, 3) == 3
    assert append_op(3, 3) == 33
    assert multiply_op(0, 11) == 0
    assert multiply_op(123, 11) == 1353
    assert divide_op(118, 7) == 16
    assert divide_op(16, 7) == 2
    assert replace_op(101, 1, 8) == 808
    assert replace_op(0, 0, 8) == 8
    assert octal_op(123) == 173
    assert octal_op(173) == 255
    assert backspace_op(26) == 2
    assert backspace_op(2) == 0

    #filename = "test.txt"
    filename = "input.txt"
    ops = []
    with open(filename, "r") as f:
        for button in f.read().split():
            expr = button[1:-1]
            ops.append(to_operation(expr))

    reachable = find_reachable(ops)
    print(sum(reachable))


if __name__ == "__main__":
    main()
