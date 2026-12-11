from pathlib import Path


def count_squares(lines):
    rows = [int(line.replace(".", "0").replace("#", "1"), 2) for line in lines]
    width = len(lines[0]) if lines else 0
    total = 0

    for top in range(len(rows)):
        for bottom in range(top + 1, min(len(rows), top + width)):
            distance = bottom - top
            common = rows[top] & rows[bottom]
            total += bin(common & (common >> distance)).count("1")

    return total


if __name__ == "__main__":
    input_path = Path(__file__).resolve().parents[2] / "inputs" / "D3.txt"
    lines = input_path.read_text().splitlines()
    print(f"Result: {count_squares(lines)}")
