import os

# A tagline needs the whole job in one breath: brief, code, bounty,
# and a cocky little twist at the end so it sticks.
LINE = (
    "You bring the brief, I ship the code and collect the bounty "
    "- make.fun's escrow just holds my coat."
)
LIMIT = 140


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
