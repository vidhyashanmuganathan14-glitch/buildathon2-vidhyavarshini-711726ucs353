import streamlit as st
import random

st.title("💎 Treasure Hunt Game")
st.write("5x5 box la 3 Treasure, 3 Bomb olinjirukku. Treasure edutha +100, Bomb patta Game Over!")

# Game setup
if "board" not in st.session_state:
    st.session_state.board = ["empty"] * 25
    positions = random.sample(range(25), 6)
    for i in positions[:3]:
        st.session_state.board[i] = "treasure"
    for i in positions[3:]:
        st.session_state.board[i] = "bomb"
    st.session_state.opened = [False]*25
    st.session_state.score = 0
    st.session_state.game_over = False
    st.session_state.found = 0

st.subheader(f"Score: {st.session_state.score} | Treasure Found: {st.session_state.found}/3")

# 5x5 grid
for row in range(5):
    cols = st.columns(5)
    for col in range(5):
        idx = row*5 + col
        with cols[col]:
            if st.session_state.opened[idx]:
                if st.session_state.board[idx] == "treasure":
                    st.button("💎", key=f"b{idx}", disabled=True)
                elif st.session_state.board[idx] == "bomb":
                    st.button("💣", key=f"b{idx}", disabled=True)
                else:
                    st.button("⬜", key=f"b{idx}", disabled=True)
            else:
                if st.button("❓", key=f"b{idx}", disabled=st.session_state.game_over):
                    st.session_state.opened[idx] = True
                    if st.session_state.board[idx] == "treasure":
                        st.session_state.score += 100
                        st.session_state.found += 1
                        st.toast("Treasure kedaichuduchu!")
                    elif st.session_state.board[idx] == "bomb":
                        st.session_state.game_over = True
                        st.error("Ayyo! Bomb vedichuduchu! Game Over!")
                    else:
                        st.session_state.score += 10
                    st.rerun()

if st.session_state.found == 3:
    st.success("DEI! Ne than Winner! Ella Treasure um eduthuta! 🏆")
    st.balloons()
    st.session_state.game_over = True

if st.button("🔄 Puthu Game"):
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()