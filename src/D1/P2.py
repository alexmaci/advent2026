from pathlib import Path

input_path = Path(__file__).resolve().parents[2] / "inputs" / "D1.txt"
frequencies = {}

# Count ID frequencies
with input_path.open("r") as file:
    for line in file:
        number = int(line.strip())
        frequencies[number] = frequencies.get(number, 0) + 1

# Find the three least frequent IDs
first = (None, float("inf"))
second = (None, float("inf"))
third = (None, float("inf"))

for number, count in frequencies.items():
    if count < first[1]:
        third = second
        second = first
        first = (number, count)

    elif count < second[1]:
        third = second
        second = (number, count)

    elif count < third[1]:
        third = (number, count)

# Calculate result
result = first[0] * second[0] * third[0]

print(f"First:  {first}")
print(f"Second: {second}")
print(f"Third:  {third}")
print(f"Result: {result}")
