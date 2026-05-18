import streamlit as st

# Set up the web page title and layout
st.set_page_config(page_title="Judiciary Breakroom: Tic-Tac-Toe", layout="centered")
st.title("🎯 Tic-Tac-Toe (Click to Play)")
st.write("Click on any empty square to make your move.")

# Initialize the game state memory in the web browser session
if "board" not in st.session_state:
    st.session_state.board = [" "] * 9
if "current_player" not in st.session_state:
    st.session_state.current_player = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None

def check_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] == player:
            return True
    return False

def handle_click(index):
    # Only allow a move if the square is empty and there is no winner yet
    if st.session_state.board[index] == " " and not st.session_state.winner:
        st.session_state.board[index] = st.session_state.current_player
        
        # Check if this move won the game
        if check_winner(st.session_state.board, st.session_state.current_player):
            st.session_state.winner = st.session_state.current_player
        # Check for a draw
        elif " " not in st.session_state.board:
            st.session_state.winner = "Draw"
        else:
            # Switch players
            st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"

# Create a 3x3 grid layout using Streamlit columns
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        index = i * 3 + j
        label = st.session_state.board[index]
        
        # Display the grid buttons. Clicking triggers the handle_click logic.
        cols[j].button(
            label if label != " " else "  ", 
            key=f"btn_{index}", 
            on_click=handle_click, 
            args=(index,),
            use_container_width=True
        )

# Display game status updates below the board
if st.session_state.winner:
    if st.session_state.winner == "Draw":
        st.info("🤝 It's a draw! Well played.")
    else:
        st.success(f"🎉 Player {st.session_state.winner} Wins the Game!")
else:
    st.write(f"👉 Current Turn: **Player {st.session_state.current_player}**")

# Reset button to restart the game
if st.button("Reset Game", type="primary"):
    st.session_state.board = [" "] * 9
    st.session_state.current_player = "X"
    st.session_state.winner = None
    st.rerun()
