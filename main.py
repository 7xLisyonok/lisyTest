from game import Game
from menu import Menu


def start_new_game():
    game = Game(21, 21)
    game.run()


def main():
    main_menu = Menu("=== Консольная игра ===", ["Новая игра", "Выход"])

    while True:
        choice = main_menu.run()

        if choice == 0:
            start_new_game()
        elif choice == 1:
            print("\nВыход. До скорых встреч!")
            break


if __name__ == "__main__":
    main()
