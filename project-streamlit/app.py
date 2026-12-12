import streamlit as st
import random

st.set_page_config(page_title="Jolly Treasure Hunt", page_icon="🎉")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #ff9a9e, #fad0c4, #ffecd2, #a18cd1); }
h1, p { color: #4a00e0 !important; text-align: center; font-weight: bold; }
div.stButton > button { background: #ff0080; color: white; font-weight: bold; border-radius: 20px; height: 60px; font-size: 22px; border: 3px solid white; }
</style>
""", unsafe_allow_html=True)

st.title("🎉 JOLLY TREASURE HUNT 🎉")
st.write("Jolly ya vilayadu! Treasure edutha Party! Bomb patta Comedy!")

jokes = [
    "Ayyo! Bomb! Un luck ku oru salute! 😂",
    "Ayyo paavam! Bomb vedichuduchu! 😭😂",
    "Oops! Treasure ku badhila Bomb eduthiteenga! 😆",
    "Ayyo! Bomb! Paravala, thirumba try pannalam! 💪"
]

praise = [
    "Super! Mass! 💎🔥",
    "Wow! Super ah eduthiteenga! 👑",
    "Ayyo! Semma luck! 🍀",
    "Wow! Treasure King / Queen neenga than! 🏆"
]

if "board" not in st.session_state:
    st.session_state.board = ["empty"]*25
    pos = random.sample(range(25), 7)
    for i in pos[:4]: st.session_state.board[i] = "treasure"
    for i in pos[4:]: st.session_state.board[i] = "bomb"
    st.session_state.opened = [False]*25
    st.session_state.score = 0
    st.session_state.found = 0
    st.session_state.over = False
    st.session_state.msg = "Yaarukku Treasure kedaikum nu paapom! 😎"

c1, c2, c3 = st.columns(3)
c1.metric("⭐ Score", st.session_state.score)
c2.metric("💎 Treasure", f"{st.session_state.found}/4")
c3.metric("🎲 Status", "Jolly Mode ON")

st.subheader(st.session_state.msg)

for r in range(5):
    cols = st.columns(5)
    for c in range(5):
        idx = r*5+c
        with cols[c]:
            if st.session_state.opened[idx]:
                e = "💎" if st.session_state.board[idx]=="treasure" else "💣" if st.session_state.board[idx]=="bomb" else "🍭"
                st.button(e, key=f"o{idx}", disabled=True)
            else:
                if st.button("🎁", key=f"b{idx}", disabled=st.session_state.over):
                    st.session_state.opened[idx] = True
                    if st.session_state.board[idx] == "treasure":
                        st.session_state.score += 100
                        st.session_state.found += 1
                        st.session_state.msg = random.choice(praise)
                        st.balloons()
                    elif st.session_state.board[idx] == "bomb":
                        st.session_state.msg = random.choice(jokes)
                        st.session_state.score -= 50
                    else:
                        st.session_state.score += 20
                        st.session_state.msg = "🍭 Candy kedaichuduchu! +20! Jolly!"
                    st.rerun()

if st.session_state.found == 4:
    st.success("🏆 NEEGA THAN JOLLY WINNER! PARTY TIME! 🎊🎊🎊")
    st.balloons()
    st.snow()
    st.session_state.over = True

if st.button("🔄 Thumba Jolly Vilayadu"):
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()