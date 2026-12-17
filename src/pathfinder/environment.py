from dataclasses import dataclass

@dataclass
class GridWorld:
    rows: tuple[str, ...]
    start: tuple[int, int]
    goal: tuple[int, int]
    position: tuple[int, int] | None = None

    def __post_init__(self):
        if not self.rows or any(len(row) != len(self.rows[0]) for row in self.rows):
            raise ValueError("Grid must be non-empty and rectangular")
        if self.position is None:
            self.position = self.start
        for point in (self.start, self.goal):
            r, c = point
            if not (0 <= r < len(self.rows) and 0 <= c < len(self.rows[0])) or self.rows[r][c] == "#":
                raise ValueError(f"Invalid grid point: {point}")

    def observe(self) -> dict:
        return {"map": list(self.rows), "position": list(self.position), "goal": list(self.goal)}

    def move(self, direction: str) -> dict:
        offsets = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
        if direction not in offsets:
            return {"ok": False, "error": "unknown_direction"}
        r, c = self.position
        dr, dc = offsets[direction]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < len(self.rows) and 0 <= nc < len(self.rows[0])):
            return {"ok": False, "error": "outside_map"}
        if self.rows[nr][nc] == "#":
            return {"ok": False, "error": "blocked"}
        self.position = (nr, nc)
        return {"ok": True, "position": [nr, nc], "goal_reached": self.is_complete()}

    def is_complete(self) -> bool:
        return self.position == self.goal
