import random

from .board import Board
from .player import Player


class TicTacToe:
    def __init__(self):
        self.board = Board()

        self.players = {
            "X": Player("X"),
            "O": Player("O"),
        }

        self.current_player = random.choice(["X", "O"])
        self.winner = None
        self.game_over = False

    def make_move(self, cell: int) -> bool:
        if self.game_over:
            return False

        if not self.board.is_valid_cell(cell):
            return False

        self.board.place(
            cell,
            self.current_player,
        )

        if self.board.has_won(self.current_player):
            self.winner = self.current_player
            self.game_over = True
            return True

        if self.board.is_full():
            self.game_over = True
            return True

        self.switch_player()

        return True

    def switch_player(self) -> None:
        self.current_player = (
            "O"
            if self.current_player == "X"
            else "X"
        )

    def is_draw(self) -> bool:
        return self.game_over and self.winner is None

    def reset(self) -> None:
        self.board.reset()
        self.current_player = random.choice(["X", "O"])
        self.winner = None
        self.game_over = False