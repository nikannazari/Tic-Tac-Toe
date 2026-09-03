class Board:
    WINNING_COMBINATIONS = (
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9),
        (1, 4, 7),
        (2, 5, 8),
        (3, 6, 9),
        (1, 5, 9),
        (3, 5, 7),
    )

    def __init__(self):
        self.cells = [" "] * 10

    def is_valid_cell(self, cell: int) -> bool:
        return 1 <= cell <= 9 and self.cells[cell] == " "

    def place(self, cell: int, player: str) -> None:
        if not self.is_valid_cell(cell):
            raise ValueError("Invalid cell.")

        self.cells[cell] = player

    def is_full(self) -> bool:
        return " " not in self.cells[1:]

    def has_won(self, player: str) -> bool:
        return any(
            self.cells[a] == self.cells[b] == self.cells[c] == player
            for a, b, c in self.WINNING_COMBINATIONS
        )

    def reset(self) -> None:
        self.cells = [" "] * 10