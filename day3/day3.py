from pathlib import Path
from time import perf_counter

grid: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()

height: int = len(grid)
width: int = len(grid[0])


def inGridY(y: int) -> bool:
    return 0 <= y < height


def inGridX(x: int) -> bool:
    return 0 <= x < width


def isTree(x: int, y: int) -> bool:
    return inGridX(x) and inGridY(y) and grid[y][x] == "#"


def searchSquare(startY: int, startX: int) -> int:
    """Axis-aligned squares whose top-left corner is (startX, startY)."""
    count: int = 0
    for i in range(1, min(height - startY, width - startX)):
        if isTree(startX + i, startY) and isTree(startX, startY + i) and isTree(startX + i, startY + i):
            count += 1
    return count


def searchSquareAllRotations(startY: int, startX: int) -> int:
    """
    All squares (rotated or not) having (startX, startY) as a vertex.

    The edge leaving the start vertex is the vector (a, b) with a >= 1 and b >= 0.
    Rotated by 90 degrees it becomes (-b, a). The 4 corners are therefore:
        P, P + (a, b), P + (a - b, a + b), P + (-b, a)
    Restricting (a, b) to that quadrant counts each square exactly once
    (b = 0 gives the axis-aligned squares).
    """
    count: int = 0
    for a in range(1, min(width - startX, height - startY)):
        for b in range(min(startX, height - startY - a - 1) + 1):
            if (isTree(startX + a, startY + b) and
                    isTree(startX + a - b, startY + a + b) and
                    isTree(startX - b, startY + a)):
                count += 1
    return count


startTime: float = perf_counter()

squareCount: int = 0
rotatedSquareCount: int = 0

for y in range(height):
    for x in range(width):
        if grid[y][x] == "#":
            squareCount += searchSquare(y, x)
            rotatedSquareCount += searchSquareAllRotations(y, x)

print(f"Step 1: {squareCount}")
print(f"Step 2: {rotatedSquareCount}")

print(f"Time taken: {perf_counter() - startTime:.3f}s")
