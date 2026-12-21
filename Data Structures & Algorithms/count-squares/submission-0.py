class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        point = tuple(point)
        self.points[point] += 1

    def count(self, point: List[int]) -> int:
        x1, y1 = point
        ans = 0
        for (x2, y2), count2 in list(self.points.items()):
            if abs(x1 - x2) == 0 or abs(x1 - x2) != abs(y1 - y2):
                continue
            ans += count2 * self.points[(x1, y2)] * self.points[(x2, y1)]
        return ans