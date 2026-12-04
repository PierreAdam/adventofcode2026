from pathlib import Path
from time import perf_counter

startTime: float = perf_counter()

lines = Path(__file__).with_name("input.txt").read_text().split()


def search_pattern(line: str) -> str:
    """Return the shortest repeating pattern for the line
    A length n is valid when, for every residue r, all known characters at positions r, r+n, r+2n, ... are identical.
    """
    for n in range(1, len(line) + 1):
        pattern: list[str] = []
        for r in range(n):
            chars = set(line[r::n])
            chars.discard("?")
            if len(chars) > 1:  # conflict -> n is not a valid pattern length
                break
            pattern.append(chars.pop() if chars else "r")
        else:
            return "".join(pattern)

    return "?"


def find_pattern(line: str) -> str:
    pattern = search_pattern(line)
    if pattern == "?":
        # Should not happen
        raise RuntimeError("Unable to find a pattern in the barcode")
    return pattern


produce_of_barcode: int = 0
output: list[str] = []

for line in lines:
    pattern = find_pattern(line)
    output.append(f"[{len(pattern)}|{pattern}] : {line}")
    produce_of_barcode += len(pattern)

print("\n".join(output))

# Single barcode
sb: str = "".join(lines)
sb_pattern = find_pattern(sb)
print(f"[{len(sb_pattern)}|{sb_pattern}] : =Single barcode=")

print("\n\n")
print(f"Produce of barcode: {produce_of_barcode}")
print(f"Single barcode: {len(sb_pattern)}")
print(f"Time taken: {perf_counter() - startTime:.3f}s")
