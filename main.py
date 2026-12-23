import os

# A tagline needs the whole job in one breath: brief, code, bounty,
# and a cocky little twist at the end so it sticks.
LINE = (
    "You bring the brief, I ship the code and collect the bounty "
    "- make.fun's escrow just holds my coat."
)
LIMIT = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    # The pitch must land in a single breath: no breaks, no overflow.
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"tagline must be 1-{LIMIT} chars")
    return line


def main():
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
