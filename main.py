import os
import sys


def find_case(input_dir):
    for name in sorted(os.listdir(input_dir)):
        if name.endswith(".in"):
            return name[:-3]
    return "case"


def parse(data):
    tokens = data.split()
    count = int(tokens[0])
    pos = 1
    mazes = []
    for _ in range(count):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        mazes.append((rows, cols, tokens[pos:pos + rows]))
        pos += rows
    return mazes


TABLE = bytes.maketrans(b".SE#", b"1110")


def solve(rows, cols, grid):
    """Bidirectional breadth-first search on two big-integer bitboards."""
    stride = cols + 2
    open_mask = 0
    start_bit = 0
    goal_bit = 0
    shift = 1
    for r in range(rows):
        line = grid[r]
        row_mask = int(line.translate(TABLE), 2)
        open_mask |= row_mask << shift
        s = line.find(b"S")
        if s >= 0:
            start_bit = (row_mask & (1 << (cols - 1 - s))) << shift
        e = line.find(b"E")
        if e >= 0:
            goal_bit = (row_mask & (1 << (cols - 1 - e))) << shift
        shift += stride

    if start_bit == goal_bit:
        return 0

    va = start_bit
    vb = goal_bit
    free_a = open_mask & ~va
    free_b = open_mask & ~vb
    fa = start_bit
    fb = goal_bit
    da = 0
    db = 0

    while True:
        if fa.bit_count() <= fb.bit_count():
            nb = ((fb << 1) | (fb >> 1) | (fb << stride) | (fb >> stride)) & free_b
            if not nb:
                return -1
            db += 1
            if nb & va:
                return da + db
            vb |= nb
            free_b &= ~nb
            fb = nb
        else:
            na = ((fa << 1) | (fa >> 1) | (fa << stride) | (fa >> stride)) & free_a
            if not na:
                return -1
            da += 1
            if na & vb:
                return da + db
            va |= na
            free_a &= ~na
            fa = na


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    case = find_case(input_dir)
    with open(os.path.join(input_dir, case + ".in"), "rb") as fh:
        mazes = parse(fh.read())
    answers = [str(solve(rows, cols, grid)) for rows, cols, grid in mazes]
    with open(os.path.join(output_dir, case + ".out"), "w", newline="\n") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    sys.exit(main())
