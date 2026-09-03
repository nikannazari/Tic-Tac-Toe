from dataclasses import dataclass


@dataclass
class Player:
    symbol: str

    def __post_init__(self):
        if self.symbol not in ("X", "O"):
            raise ValueError("Player symbol must be X or O.")