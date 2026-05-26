import random
from collections import deque


class Maze:
    WALL = "#"
    SPACE = " "

    def __init__(self, width=21, height=21):
        if width % 2 == 0 or height % 2 == 0:
            raise ValueError("Ширина и высота лабиринта должны быть нечетными числами")

        self.width = width
        self.height = height
        self.grid = [[self.WALL for _ in range(width)] for _ in range(height)]
        self.start = None
        self.end = None

    def generate(self):
        stack = [(1, 1)]
        self.grid[1][1] = self.SPACE

        while stack:
            x, y = stack[-1]
            neighbors = []

            for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
                nx, ny = x + dx, y + dy
                if 1 <= nx < self.width - 1 and 1 <= ny < self.height - 1:
                    if self.grid[ny][nx] == self.WALL:
                        neighbors.append((nx, ny))

            if neighbors:
                nx, ny = random.choice(neighbors)
                wall_x = x + (nx - x) // 2
                wall_y = y + (ny - y) // 2
                self.grid[wall_y][wall_x] = self.SPACE
                self.grid[ny][nx] = self.SPACE
                stack.append((nx, ny))
            else:
                stack.pop()

        self._find_endpoints()
        return self

    def _find_endpoints(self):
        source = self._find_any_open_cell()
        if source is None:
            return

        farthest_from_source = self._bfs_farthest(source)
        if farthest_from_source is None:
            return

        farthest_from_farthest = self._bfs_farthest(farthest_from_source)
        if farthest_from_farthest is None:
            return

        self.start = farthest_from_source
        self.end = farthest_from_farthest

    def _find_any_open_cell(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] == self.SPACE:
                    return x, y
        return None

    def _bfs_farthest(self, start):
        queue = deque([start])
        visited = {start}
        farthest = start

        while queue:
            x, y = queue.popleft()
            farthest = (x, y)

            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if (nx, ny) not in visited and self.grid[ny][nx] == self.SPACE:
                        visited.add((nx, ny))
                        queue.append((nx, ny))

        return farthest

    def is_walkable(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x] == self.SPACE
        return False

    def render(self, player=None, direction="right"):
        player_color = "\x1b[93m"
        reset = "\x1b[0m"
        lines = []

        for y, row in enumerate(self.grid):
            line = []
            for x, cell in enumerate(row):
                if player == (x, y):
                    token = "Yo" if direction == "left" else "oY"
                    line.append(f"{player_color}{token}{reset}")
                elif self.start == (x, y):
                    line.append("<>")
                elif self.end == (x, y):
                    line.append("O ")
                elif cell == self.WALL:
                    line.append("##")
                else:
                    line.append("  ")
            lines.append("".join(line))

        return "\n".join(lines)

    def __str__(self):
        return self.render()
