import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python lines.py filename")

try:
    with open(sys.argv[1], "r") as file:
        count = 0

        for line in file:
            line = line.strip()

            if line == "" or line.startswith("#"):
                continue

            count += 1

        print(count)

except FileNotFoundError:
    sys.exit("File does not exist.")