import os
import msvcrt


class Menu:
    def __init__(self, title, items, hint=None):
        self.title = title
        self.items = items
        self.selected_index = 0
        self.hint = hint or "Используйте стрелки ↑ ↓ или W/S, Enter для выбора."
        self._highlight = "\x1b[7m"
        self._reset = "\x1b[0m"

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
            elif key == "\r":
                return "enter"
            elif key == "\x1b":
                return "escape"
            elif key.lower() == "w":
                return "up"
            elif key.lower() == "s":
                return "down"

    def _draw(self):
        self._clear_screen()
        print(f"{self.title}\n")

        for index, item in enumerate(self.items):
            prefix = ">" if index == self.selected_index else " "
            if index == self.selected_index:
                print(f"{self._highlight}{prefix} {item}{self._reset}")
            else:
                print(f"  {item}")

        print(f"\n{self.hint}")

    def run(self):
        while True:
            self._draw()
            key = self._read_key()

            if key == "up":
                self.selected_index = (self.selected_index - 1) % len(self.items)
            elif key == "down":
                self.selected_index = (self.selected_index + 1) % len(self.items)
            elif key == "enter":
                return self.selected_index
            elif key == "escape":
                return len(self.items) - 1
