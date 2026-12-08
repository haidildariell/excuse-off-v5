import os

CHAMPION = "I restarted the checkout pod to clear a memory leak; the leak was holding everyone's abandoned carts, which are now legally considered gifts."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(line):
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(line))
    return line


def write_entry(line):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main():
    line = validate_entry(CHAMPION)
    write_entry(line)


if __name__ == "__main__":
    main()
