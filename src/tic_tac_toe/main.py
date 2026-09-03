from tic_tac_toe.game.game import TicTacToe
from tic_tac_toe.utils.input_validator import get_valid_cell


def display_board(game: TicTacToe) -> None:
    cells = game.board.cells

    print()
    print(f" {cells[1]} | {cells[2]} | {cells[3]} ")
    print("---+---+---")
    print(f" {cells[4]} | {cells[5]} | {cells[6]} ")
    print("---+---+---")
    print(f" {cells[7]} | {cells[8]} | {cells[9]} ")
    print()


def main() -> None:
    game = TicTacToe()

    print("=" * 30)
    print("        TIC-TAC-TOE")
    print("=" * 30)

    while not game.game_over:
        display_board(game)

        print(
            f"Player {game.current_player}'s turn"
        )

        cell = get_valid_cell()

        if not game.make_move(cell):
            print(
                "That cell is already occupied. "
                "Choose another cell."
            )

    display_board(game)

    if game.winner:
        print(
            f"🎉 Player {game.winner} has won!"
        )
    else:
        print("🤝 It's a draw!")


if __name__ == "__main__":
    main()