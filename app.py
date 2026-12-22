
import streamlit as st
from game import create_board, check_winner, is_draw, find_best_move

st.set_page_config(
    page_title="Battle Arena | Tic Tac Toe",
    page_icon="⚔️",
    layout="wide"
)

# -------------------- GAME STATE --------------------

if "board" not in st.session_state:
    st.session_state.board = create_board()

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "message" not in st.session_state:
    st.session_state.message = "YOUR TURN! CHOOSE YOUR BATTLE TILE"

if "scores" not in st.session_state:
    st.session_state.scores = {"human": 0, "ai": 0, "draw": 0}

if "round" not in st.session_state:
    st.session_state.round = 1

# -------------------- DESIGN --------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@700;800;900&display=swap');

.stApp {
    background:
      radial-gradient(ellipse at 50% 35%, #c4d78c 0%, transparent 55%),
      linear-gradient(180deg, #8ec9e6 0%, #d9e6ae 45%, #527e42 100%);
    font-family: 'Nunito', sans-serif;
    color: #fff;
}

header, footer, #MainMenu {
    visibility: hidden;
}

.block-container {
    max-width: 1050px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Header */

.battle-title {
    text-align: center;
    font-family: 'Lilita One', cursive;
    font-size: clamp(2.5rem, 6vw, 4.5rem);
    color: #fff5c9;
    -webkit-text-stroke: 2px #70431d;
    text-shadow: 0 5px 0 #74421e, 0 9px 12px #0008;
    margin-bottom: 0;
    animation: titlePop .6s ease-out;
}

.battle-subtitle {
    text-align: center;
    color: #fff;
    font-size: 1rem;
    font-weight: 900;
    text-shadow: 0 2px 4px #31502d;
    letter-spacing: 2px;
    margin-bottom: 25px;
}

@keyframes titlePop {
    0% { transform: scale(.7); opacity: 0; }
    75% { transform: scale(1.08); }
    100% { transform: scale(1); opacity: 1; }
}

/* Player panels */

.player-panel {
    border: 4px solid #70421e;
    border-radius: 18px;
    padding: 12px;
    text-align: center;
    box-shadow: 0 6px 0 #573116, 0 9px 15px #0004;
    min-height: 130px;
}

.player-panel.blue {
    background: linear-gradient(135deg, #246bb5, #163c7b);
}

.player-panel.red {
    background: linear-gradient(135deg, #ed5b43, #a92d35);
}

.avatar {
    font-size: 3rem;
    filter: drop-shadow(0 4px 2px #0005);
}

.player-label {
    font-family: 'Lilita One', cursive;
    font-size: 1.3rem;
    color: #fff7d9;
    text-shadow: 0 3px 2px #0007;
}

.player-piece {
    font-size: 1.4rem;
    font-weight: 900;
}

/* Round banner */

.round-banner {
    text-align: center;
    background: linear-gradient(180deg, #ffdf64, #d58a1f);
    border: 4px solid #87501c;
    border-radius: 16px;
    padding: 15px 5px;
    color: #713b16;
    font-family: 'Lilita One', cursive;
    font-size: 1.5rem;
    text-shadow: 0 1px #fff5b2;
    box-shadow: 0 6px 0 #70421e;
    margin: 15px 0;
}

/* Arena */

.arena {
    background:
      linear-gradient(145deg, #d6c49b, #a68a61);
    border: 10px solid #79542f;
    border-radius: 30px;
    padding: 16px;
    box-shadow:
      0 10px 0 #50351e,
      inset 0 0 0 5px #edcf8a,
      0 18px 25px #0005;
    margin: 20px auto;
}

/* Game status */

.status-banner {
    background: linear-gradient(90deg, #71441f, #a46a2e, #71441f);
    border: 3px solid #f6ce6d;
    border-radius: 14px;
    padding: 12px;
    text-align: center;
    color: #fff6d5;
    font-family: 'Lilita One', cursive;
    font-size: 1.25rem;
    text-shadow: 0 2px 3px #0007;
    box-shadow: 0 4px 0 #593619;
    margin-bottom: 15px;
}

/* Stone battle tiles */

.stButton {
    width: 100%;
}

.stButton > button {
    width: 100%;
    min-height: 145px !important;
    height: 145px !important;
    border-radius: 18px !important;
    border: 5px solid #89673e !important;
    background:
      linear-gradient(145deg, #e9d5a5, #bda078) !important;
    box-shadow:
      inset 0 3px 5px #fff8,
      inset 0 -5px 4px #79532d55,
      0 7px 0 #624526,
      0 10px 12px #0004 !important;
    color: white !important;
    font-size: 4.6rem !important;
    font-weight: 900 !important;
    transition: transform .15s ease, filter .15s ease !important;
    padding: 0 !important;
}

.stButton > button p {
    font-size: 4.6rem !important;
    line-height: 1 !important;
    text-shadow: 0 4px 4px #0004;
}

.stButton > button:hover:not(:disabled) {
    transform: translateY(-5px) scale(1.025) !important;
    filter: brightness(1.12);
    border-color: #ffe18a !important;
    box-shadow:
      0 0 18px #fff5a9,
      0 10px 0 #624526 !important;
}

.stButton > button:disabled {
    opacity: 1 !important;
    cursor: default !important;
}

/* New game */

[data-testid="stBaseButton-primary"] {
    background: linear-gradient(180deg, #55d75e, #159b3d) !important;
    border: 4px solid #e8d47d !important;
    border-radius: 16px !important;
    min-height: 60px !important;
    color: white !important;
    font-family: 'Lilita One', cursive !important;
    font-size: 1.4rem !important;
    text-shadow: 0 2px 3px #14531e;
    box-shadow: 0 6px 0 #24642a !important;
}

[data-testid="stBaseButton-primary"]:hover {
    filter: brightness(1.12);
    transform: translateY(-3px);
}

/* Scoreboard */

.score-title {
    text-align: center;
    font-family: 'Lilita One', cursive;
    font-size: 1.8rem;
    color: #fff3bc;
    -webkit-text-stroke: 1px #70421e;
    text-shadow: 0 3px 3px #0005;
    margin-top: 25px;
}

.score-card {
    background: linear-gradient(145deg, #76502d, #4c321e);
    border: 3px solid #edc66b;
    border-radius: 16px;
    text-align: center;
    padding: 12px;
    box-shadow: 0 5px 0 #392416;
}

.score-name {
    color: #ffebbd;
    font-weight: 900;
    font-size: .85rem;
}

.score-value {
    color: #fff;
    font-family: 'Lilita One', cursive;
    font-size: 2.4rem;
}

.footer {
    text-align: center;
    color: #fff4d0;
    text-shadow: 0 2px 3px #0007;
    font-size: .85rem;
    font-weight: 900;
    margin-top: 25px;
}

@media (max-width: 600px) {
    .stButton > button {
        min-height: 90px !important;
        height: 90px !important;
        font-size: 3rem !important;
    }

    .stButton > button p {
        font-size: 3rem !important;
    }

    .arena {
        padding: 8px;
        border-width: 6px;
    }
}

</style>
""", unsafe_allow_html=True)

# -------------------- GAME FUNCTIONS --------------------

def finish_game(result, message):
    st.session_state.game_over = True
    st.session_state.message = message
    st.session_state.scores[result] += 1


def reset_game():
    st.session_state.board = create_board()
    st.session_state.game_over = False
    st.session_state.message = "⚔️ YOUR TURN! CHOOSE YOUR BATTLE TILE"
    st.session_state.round += 1


def make_move(position):
    board = st.session_state.board

    if board[position] != " " or st.session_state.game_over:
        return

    # Human move: shield
    board[position] = "O"

    if check_winner(board) == "O":
        finish_game("human", "🏆 VICTORY! YOU WON THE BATTLE!")
        return

    if is_draw(board):
        finish_game("draw", "🤝 PEACE! THE BATTLE ENDS IN A DRAW!")
        return

    # AI move: swords
    ai_move = find_best_move(board)

    if ai_move is not None:
        board[ai_move] = "X"

    if check_winner(board) == "X":
        finish_game("ai", "🤖 THE OPPONENT WINS!")
        return

    if is_draw(board):
        finish_game("draw", "🤝 PEACE! THE BATTLE ENDS IN A DRAW!")
        return

    st.session_state.message = "⚔️ YOUR TURN! CHOOSE YOUR BATTLE TILE"


# -------------------- HEADER --------------------

st.markdown(
    '<div class="battle-title">BATTLE ARENA</div>'
    '<div class="battle-subtitle">⚔️ THE ULTIMATE TIC TAC TOE SHOWDOWN ⚔️</div>',
    unsafe_allow_html=True
)

# -------------------- PLAYER PANELS --------------------

left, middle, right = st.columns([1, 1.15, 1])

with left:
    st.markdown("""
    <div class="player-panel blue">
        <div class="avatar">🛡️</div>
        <div class="player-label">YOU</div>
        <div class="player-piece">SHIELD WARRIOR</div>
    </div>
    """, unsafe_allow_html=True)

with middle:
    st.markdown(
        f'<div class="round-banner">🏆 ROUND {st.session_state.round}</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown("""
    <div class="player-panel red">
        <div class="avatar">👹</div>
        <div class="player-label">OPPONENT</div>
        <div class="player-piece">MINIMAX AI</div>
    </div>
    """, unsafe_allow_html=True)

# -------------------- GAME STATUS --------------------

st.markdown(
    f'<div class="status-banner">{st.session_state.message}</div>',
    unsafe_allow_html=True
)

# -------------------- GAME BOARD --------------------

st.markdown('<div class="arena">', unsafe_allow_html=True)

for row in range(3):
    columns = st.columns(3, gap="small")

    for col in range(3):
        position = row * 3 + col
        value = st.session_state.board[position]

        # Visual pieces; game logic remains X and O
        if value == "X":
            label = "⚔️"
        elif value == "O":
            label = "🛡️"
        else:
            label = " "

        with columns[col]:
            st.button(
                label,
                key=f"tile_{position}",
                use_container_width=True,
                disabled=(value != " " or st.session_state.game_over),
                on_click=make_move,
                args=(position,)
            )

st.markdown('</div>', unsafe_allow_html=True)

# -------------------- REMATCH --------------------

st.button(
    "⚔️  REMATCH",
    type="primary",
    use_container_width=True,
    on_click=reset_game
)

# -------------------- SCOREBOARD --------------------

st.markdown(
    '<div class="score-title">🏆 BATTLE TROPHIES</div>',
    unsafe_allow_html=True
)

a, b, c = st.columns(3)

with a:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-name">🛡️ YOUR WINS</div>
        <div class="score-value">{st.session_state.scores["human"]}</div>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-name">🤝 DRAWS</div>
        <div class="score-value">{st.session_state.scores["draw"]}</div>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-name">⚔️ AI WINS</div>
        <div class="score-value">{st.session_state.scores["ai"]}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    BUILT WITH PYTHON · MINIMAX AI · BATTLE ARENA
</div>
""", unsafe_allow_html=True)
