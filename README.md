# ⚔️ Tic-Tac-Toe AI – Battle Arena

A fantasy-themed Tic-Tac-Toe game where you challenge an unbeatable AI opponent powered by the **Minimax Algorithm**.

Built using Python and Streamlit as part of my **CODSOFT Artificial Intelligence Internship – Task 2**.

## 🎮 Project Preview

A custom Battle Arena experience featuring a warrior-versus-AI theme, a stone-style game board, and an interactive scoreboard.

## ✨ Features

- 🤖 **Unbeatable AI Opponent** – Uses the Minimax algorithm to make optimal decisions.
- 🧠 **Strategic Gameplay** – Evaluates possible future moves before choosing an action.
- ⚔️ **Fantasy-Themed Interface** – Custom Battle Arena design with a warrior and AI opponent.
- 🎯 **Interactive Game Board** – Play using a responsive 3×3 board.
- 🏆 **Score Tracking** – Keeps track of player wins, AI wins, and draws.
- 🔄 **Rematch Option** – Start a new round instantly.
- 🎨 **Custom Styling** – CSS-based visual effects, gradients, and hover animations.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Game logic and AI implementation |
| Streamlit | Interactive web application |
| Minimax Algorithm | AI decision-making |
| HTML & CSS | Interface styling and visual effects |

## 🧠 How the AI Works

The project uses the **Minimax Algorithm**, a recursive decision-making algorithm commonly used in two-player games.

The AI evaluates possible moves and selects the move that gives it the best possible outcome, assuming the human player also plays optimally.

### Game Logic

- **X:** AI opponent (maximizing player)
- **O:** Human player (minimizing player)
- **AI Win:** +1
- **Human Win:** -1
- **Draw:** 0

The algorithm explores possible game states and chooses the move with the highest achievable score.

As a result, the AI cannot be defeated when it plays correctly. A draw is the best possible result for a human player using optimal strategy.

## 📁 Project Structure

```text
CODSOFT_TASK2_TicTacToe/
│
├── app.py             # Streamlit application and user interface
├── game.py            # Game logic and Minimax algorithm
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
└── .gitignore         # Git ignored files
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tanishqbhorpe/CODSOFT_TASK2_TicTacToe.git
```

### 2. Navigate to the Project Folder

```bash
cd CODSOFT_TASK2_TicTacToe
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Implementing recursive algorithms in Python.
- Understanding game-tree search and decision-making.
- Applying the Minimax algorithm to a competitive game.
- Managing game states and player interactions.
- Building interactive applications using Streamlit.
- Customizing interfaces with CSS.

## 🚀 Future Improvements

- Add difficulty levels.
- Introduce sound effects and background music.
- Add multiplayer support.
- Implement additional game modes.
- Improve mobile gameplay experience.

## 👨‍💻 Developer

**Tanishq Bhorpe**

Artificial Intelligence Intern – CODSOFT

**Internship Task:** Task 2 – Tic-Tac-Toe AI

🔗 **GitHub:** https://github.com/tanishqbhorpe

---

⭐ If you like this project, consider giving the repository a star!

*Built with Python, strategy, and creativity. ⚔️*
