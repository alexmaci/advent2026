from pathlib import Path

# Resolve input path
script_path = Path(__file__).resolve()
input_path = script_path.parents[2] / "inputs" / "D2.txt"

# Read instructions
program = input_path.read_text().strip()

# Map colors to positions
positions = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

# Initial state
cycles = 0
current = 0

# Count completed cycles
for instruction in program:
    target = positions[instruction]

    if target <= current:
        cycles += 1

    current = target

# Calculate total distance
total_distance = cycles * 6 + current

print(f"Result: {total_distance}")
