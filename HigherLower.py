import streamlit as st
import random

st.set_page_config(page_title="Higher Lower Game", layout="centered")

st.title("🎮 Higher – Lower Game")
st.write("Guess who has **more followers** 👇")

# ---------- DATA ----------
gamedata1 = [
    {'name': 'Lionel Messi','followers': 580,'role': 'footballer','age': 37},
    {'name': 'Virat Kohli','followers': 260,'role': 'cricketer','age': 36},
    {'name': 'Taylor Swift','followers': 420,'role': 'singer','age': 34},
    {'name': 'Elon Musk','followers': 180,'role': 'entrepreneur','age': 53},
    {'name': 'LeBron James','followers': 160,'role': 'basketball player','age': 39},
    {'name': 'Emma Watson','followers': 90,'role': 'actor','age': 33},
    {'name': 'Tom Holland','followers': 110,'role': 'actor','age': 28},
    {'name': 'Selena Gomez','followers': 430,'role': 'singer','age': 32},
    {'name': 'Rafael Nadal','followers': 70,'role': 'tennis player','age': 39},
    {'name': 'V. Aravindh','followers': 15,'role': 'student','age': 18}
]

gamedata2 = [
    {'name': 'Kylian Mbappé','followers': 120,'role': 'footballer','age': 26},
    {'name': 'Rohit Sharma','followers': 140,'role': 'cricketer','age': 38},
    {'name': 'Billie Eilish','followers': 115,'role': 'singer','age': 23},
    {'name': 'Mark Zuckerberg','followers': 85,'role': 'entrepreneur','age': 41},
    {'name': 'Roger Federer','followers': 100,'role': 'tennis player','age': 44},
    {'name': 'Zendaya','followers': 180,'role': 'actor','age': 28},
    {'name': 'Stephen Curry','followers': 155,'role': 'basketball player','age': 37},
    {'name': 'Ariana Grande','followers': 410,'role': 'singer','age': 32},
    {'name': 'David Warner','followers': 95,'role': 'cricketer','age': 38},
    {'name': 'Keanu Reeves','followers': 130,'role': 'actor','age': 60}
]

# ---------- SESSION STATE ----------
if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.lost = False
    st.session_state.p1 = random.choice(gamedata1)
    st.session_state.p2 = random.choice(gamedata2)

# ---------- GAME UI ----------
if not st.session_state.lost:

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Option 1")
        st.write("👤 Name:", st.session_state.p1["name"])
        st.write("🎭 Role:", st.session_state.p1["role"])
        st.write("🎂 Age:", st.session_state.p1["age"])

    with col2:
        st.subheader("Option 2")
        st.write("👤 Name:", st.session_state.p2["name"])
        st.write("🎭 Role:", st.session_state.p2["role"])
        st.write("🎂 Age:", st.session_state.p2["age"])

    choice = st.radio("Who has more followers?", ("Option 1", "Option 2"))

    if st.button("Submit Guess"):
        f1 = st.session_state.p1["followers"]
        f2 = st.session_state.p2["followers"]

        correct = (choice == "Option 1" and f1 > f2) or (choice == "Option 2" and f2 > f1)

        if correct:
            st.session_state.score += 1
            st.success(f"Correct! 🎉 Score: {st.session_state.score}")
            st.session_state.p1 = random.choice(gamedata1)
            st.session_state.p2 = random.choice(gamedata2)
        else:
            st.session_state.lost = True
            st.error("You Lost 😢")

else:
    st.subheader("🏁 Game Over")
    st.write("🎯 Final Score:", st.session_state.score)

    if st.button("Play Again"):
        st.session_state.score = 0
        st.session_state.lost = False
        st.session_state.p1 = random.choice(gamedata1)
        st.session_state.p2 = random.choice(gamedata2)
