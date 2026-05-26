import os
import msvcrt

from maze import Maze


class Game:
    def __init__(self, width=21, height=21):
        self.maze = Maze(width, height)
        self.maze.generate()
        self.player_x, self.player_y = self.maze.start
        self.player_direction = "right"

    def _clear_screen(self):
        os.system("cls" if os.name == "nt" else "clear")

    def _read_key(self):
        while True:
            key = msvcrt.getwch()

            if key in ("\x00", "\xe0"):
                key = msvcrt.getwch()
                if key == "H":
                    return "up"
                if key == "P":
                    return "down"
                if key == "K":
                    return "left"
                if key == "M":
                    return "right"
            elif key == "\r":
                return "enter"
            elif key == "\x1b":
                return "escape"
            elif key.lower() == "w":
                return "up"
            elif key.lower() == "s":
                return "down"
            elif key.lower() == "a":
                return "left"
            elif key.lower() == "d":
                return "right"

    def _move(self, direction):
        dx, dy = 0, 0

        if direction == "left":
            dx = -1
            self.player_direction = "left"
        elif direction == "right":
            dx = 1
            self.player_direction = "right"
        elif direction == "up":
            dy = -1
        elif direction == "down":
            dy = 1

        nx = self.player_x + dx
        ny = self.player_y + dy

        if self.maze.is_walkable(nx, ny):
            self.player_x = nx
            self.player_y = ny

    def _draw(self):
        self._clear_screen()
        print("=== Лабиринт ===\n")
        print(self.maze.render(player=(self.player_x, self.player_y), direction=self.player_direction))
        print("\nW/A/S/D или стрелки — ходить, Esc — выйти в меню.")

    def run(self):
        while True:
            self._draw()
            key = self._read_key()

            if key in ("left", "right", "up", "down"):
                self._move(key)
            elif key == "escape":
                break

            if (self.player_x, self.player_y) == self.maze.end:
                self._clear_screen()
                print(self.maze.render(player=(self.player_x, self.player_y), direction=self.player_direction))
                print("\nВы прошли лабиринт!")
                input("Нажмите Enter, чтобы вернуться в меню...")
                break
