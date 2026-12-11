from pathlib import Path


def count_squares(lines):
    trees = {(row, column) for row, line in enumerate(lines)
             for column, cell in enumerate(line) if cell == "#"}
    total = 0

    for row, column in trees:
        for other_row, other_column in trees:
            down = other_row - row
            right = other_column - column
            if down < 0 or right <= 0:
                continue

            if ((row + right, column - down) in trees
                    and (other_row + right, other_column - down) in trees):
                total += 1

    return total


if __name__ == "__main__":
    input_path = Path(__file__).resolve().parents[2] / "inputs" / "D3.txt"
    lines = input_path.read_text().splitlines()
    print(f"Result: {count_squares(lines)}")
