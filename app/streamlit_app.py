import sys
from pathlib import Path

import streamlit as st


# ============================================================
# PATH CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


from tic_tac_toe.game.game import TicTacToe


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Tic-Tac-Toe",
    page_icon="🎮",
    layout="centered",
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .game-title {
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0;
    }

    .game-subtitle {
        text-align: center;
        color: #777;
        margin-bottom: 2rem;
    }

    .player-card {
        text-align: center;
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(128, 128, 128, 0.25);
        margin-bottom: 1rem;
    }

    .winner {
        text-align: center;
        font-size: 1.8rem;
        font-weight: 700;
        padding: 1rem;
    }

    .draw {
        text-align: center;
        font-size: 1.8rem;
        font-weight: 700;
        padding: 1rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# GAME INITIALIZATION
# ============================================================

def initialize_game():
    if "game" not in st.session_state:
        st.session_state.game = TicTacToe()


def reset_game():
    st.session_state.game = TicTacToe()


# ============================================================
# BOARD
# ============================================================

def render_board(game: TicTacToe):

    cells = game.board.cells

    for row in range(3):

        columns = st.columns(3)

        for column in range(3):

            cell_number = row * 3 + column + 1
            value = cells[cell_number]

            if value == "X":
                label = "❌"
            elif value == "O":
                label = "⭕"
            else:
                label = str(cell_number)

            with columns[column]:

                if st.button(
                    label,
                    key=f"cell_{cell_number}",
                    use_container_width=True,
                    disabled=(
                        value != " "
                        or game.game_over
                    ),
                ):

                    game.make_move(cell_number)

                    st.rerun()


# ============================================================
# GAME STATUS
# ============================================================

def render_game_status(game: TicTacToe):

    if game.winner:

        st.markdown(
            f"""
            <div class="winner">
                🎉 Player {game.winner} Wins!
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.balloons()

    elif game.is_draw():

        st.markdown(
            """
            <div class="draw">
                🤝 It's a Draw!
            </div>
            """,
            unsafe_allow_html=True,
        )

    else:

        symbol = (
            "❌"
            if game.current_player == "X"
            else "⭕"
        )

        st.markdown(
            f"""
            <div class="player-card">
                <h3>{symbol} Player {game.current_player}'s Turn</h3>
                <p>Select an empty cell.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    initialize_game()

    game = st.session_state.game

    # --------------------------------------------------------
    # Header
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="game-title">
            🎮 Tic-Tac-Toe
        </div>

        <div class="game-subtitle">
            Classic Tic-Tac-Toe built with Python & Streamlit
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # --------------------------------------------------------
    # Game Information
    # --------------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Player X",
            "❌",
        )

    with col2:

        st.metric(
            "Player O",
            "⭕",
        )

    st.divider()

    # --------------------------------------------------------
    # Game Status
    # --------------------------------------------------------

    render_game_status(game)

    # --------------------------------------------------------
    # Board
    # --------------------------------------------------------

    render_board(game)

    st.divider()

    # --------------------------------------------------------
    # Controls
    # --------------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🔄 New Game",
            use_container_width=True,
        ):

            reset_game()
            st.rerun()

    with col2:

        if st.button(
            "🗑️ Reset Board",
            use_container_width=True,
        ):

            reset_game()
            st.rerun()

    # --------------------------------------------------------
    # Footer
    # --------------------------------------------------------

    st.divider()

    st.caption(
        "Built with Python, Object-Oriented Programming and Streamlit."
    )


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
