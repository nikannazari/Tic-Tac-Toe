# 🎮 Tic-Tac-Toe

A modular and interactive **Tic-Tac-Toe** game built with Python.

The project provides both a **Command Line Interface (CLI)** and a modern **Streamlit web interface**, while keeping the core game logic separated from the user interface.

---

## ✨ Features

* 🎮 Classic Tic-Tac-Toe gameplay
* ❌ X and ⭕ O players
* 🎲 Randomly selected first player
* 🏆 Automatic win detection
* 🤝 Draw detection
* 🔢 1–9 board positions
* 🚫 Invalid move prevention
* 🔄 New game functionality
* 💻 Command Line Interface
* 🌐 Streamlit Web Interface
* 🧩 Modular architecture
* 🏗️ Object-Oriented design

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **Streamlit**
* Python Standard Library

No external database is required.

---

## 📁 Project Structure

```text
Tic-Tac-Toe/
│
├── app/
│   └── streamlit_app.py
│
├── assets/
│
├── src/
│   └── tic_tac_toe/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── game/
│       │   ├── __init__.py
│       │   ├── board.py
│       │   ├── game.py
│       │   └── player.py
│       │
│       └── utils/
│           ├── __init__.py
│           └── input_validator.py
│
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

---

## 🏗️ Architecture

The project separates the game logic from the user interface.

```text
                ┌──────────────────────┐
                │      Streamlit       │
                │         CLI          │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │      TicTacToe       │
                │     Game Logic       │
                └──────────┬───────────┘
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
       ┌──────────────┐          ┌──────────────┐
       │    Board     │          │    Player    │
       └──────────────┘          └──────────────┘
```

### Game Layer

Responsible for:

* Managing the game state
* Managing player turns
* Validating moves
* Detecting winners
* Detecting draws
* Resetting the game

### Board

Responsible for:

* Storing board cells
* Validating cells
* Placing symbols
* Detecting winning combinations
* Detecting a full board

### Player

Represents a player using either:

```text
X
```

or:

```text
O
```

---

## ⚙️ Requirements

You need:

* Python 3.10 or newer
* pip
* `venv` support

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/nikannazari/Tic-Tac-Toe.git
cd Tic-Tac-Toe
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 💻 Run the CLI Version

From the project root:

```bash
PYTHONPATH=src python -m tic_tac_toe.main
```

The game will run directly inside your terminal.

---

## 🌐 Run the Streamlit Version

From the project root:

```bash
PYTHONPATH=src streamlit run app/streamlit_app.py
```

Streamlit will start a local web server and provide a URL similar to:

```text
http://localhost:8501
```

Open the address in your browser.

---

## 🎮 How to Play

The board contains nine positions:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

Players take turns selecting an empty position.

For example:

```text
 X | O | X
---+---+---
 O | X |  
---+---+---
   | O | X
```

A player wins by getting three symbols in a row:

* Horizontal
* Vertical
* Diagonal

---

## 🏆 Winning Combinations

The game checks these eight combinations:

```text
(1, 2, 3)
(4, 5, 6)
(7, 8, 9)

(1, 4, 7)
(2, 5, 8)
(3, 6, 9)

(1, 5, 9)
(3, 5, 7)
```

---

## 🔄 Game Flow

```text
Start Game
    │
    ▼
Select First Player
    │
    ▼
Display Board
    │
    ▼
Player Makes Move
    │
    ▼
Validate Move
    │
    ├── Invalid ──► Ask Again
    │
    ▼
Check Winner
    │
    ├── Yes ──► Game Over
    │
    ▼
Check Draw
    │
    ├── Yes ──► Game Over
    │
    ▼
Switch Player
    │
    └──────────────► Continue
```

---

## 🧩 Design Principles

The project was designed around:

* Separation of concerns
* Object-Oriented Programming
* Modular code
* Reusable game logic
* UI-independent core logic
* Simple project structure
* Type hints
* Maintainability

The core `TicTacToe` class does not depend on Streamlit, which makes it possible to use the same game engine with different interfaces.

---

## 🔮 Future Improvements

Possible future features:

* 🤖 AI opponent
* 🧠 Multiple AI difficulty levels
* 👥 Player name support
* 🏆 Scoreboard
* 📊 Match statistics
* 💾 Persistent game history
* 🎨 More advanced Streamlit UI
* 🌐 Online multiplayer
* 🔌 REST API
* 🐳 Docker support

---

## 📜 License

This project is licensed under the MIT License.

See the `LICENSE` file for details.

---

## 👨‍💻 Author

**Nikan Nazari**

GitHub:

`https://github.com/nikannazari`
