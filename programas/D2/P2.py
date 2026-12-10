from pathlib import Path

# Resolve input path
script_path = Path(__file__).resolve()
input_path = script_path.parents[2] / "inputs" / "D2.txt"

# Read instructions
program = input_path.read_text().strip()

# Distance lost relative to a full cycle
losses = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5
}

max_loss = 0

for instruction in program:
    loss = losses[instruction]

    if loss > max_loss:
        max_loss = loss

    if max_loss == 5:
        break

total_distance = len(program) * 6 - max_loss

print(f"Result: {total_distance}")
