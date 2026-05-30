import random
import streamlit as st

st.set_page_config(
    page_title="Daily Habit Builder",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        body {
            background: #e8f7f2;
        }
        [data-testid='stSidebar'] {
            background: linear-gradient(180deg, #0b3a3d, #10565a);
            color: #eef6f4;
        }
        [data-testid='stSidebar'] .css-1d391kg {
            background: transparent;
        }
        .stButton>button,
        .stButton>button span,
        .stButton>button:focus,
        .stButton>button:hover {
            color: #ffffff !important;
        }
        .stButton>button {
            border-radius: 10px;
            background-color: #4ebfa6;
        }
        .stButton>button:hover {
            background-color: #3dad91;
        }
        .stTextInput>div>div>input, textarea {
            border-radius: 12px;
        }
        .css-1kyxreq {
            background: rgba(255,255,255,0.95);
            box-shadow: 0 22px 50px rgba(0,0,0,0.08);
            border-radius: 20px;
        }
        .css-1v0mbdj.e16nr0p30 {
            padding: 1.4rem 1.6rem;
        }
        .css-18e3th9 {
            background: transparent;
        }
        .stProgress > div > div {
            background: #b7e4d5;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Session state initialization
if "nav" not in st.session_state:
    st.session_state.nav = "🌅 Daily Journal"

st.session_state.setdefault("journal", {
    "gratitude": "",
    "plan": "",
    "affirmation": "",
    "amazing": "",
    "improve": "",
    "entries": [],
})

st.session_state.setdefault("affirmations", [
    "I choose progress over perfection.",
    "I am capable, calm, and confident.",
    "Every small step today creates a stronger tomorrow.",
    "I welcome growth and joy into my daily routine.",
    "I am focused, present, and energized for what matters.",
])

st.session_state.setdefault("books", [
    {
        "title": "Think and Grow Rich",
        "author": "Napoleon Hill",
        "description": "A framework for success through mindset, focus, and persistence.",
        "reading": False,
    },
    {
        "title": "As a Man Thinketh",
        "author": "James Allen",
        "description": "A classic meditation on the power of thought and personal responsibility.",
        "reading": False,
    },
    {
        "title": "Meditations",
        "author": "Marcus Aurelius",
        "description": "Stoic reflections for building calm, strength, and inner clarity.",
        "reading": False,
    },
    {
        "title": "The Science of Getting Rich",
        "author": "Wallace D. Wattles",
        "description": "A practical study of creativity, gratitude, and abundance.",
        "reading": False,
    },
    {
        "title": "Self-Reliance",
        "author": "Ralph Waldo Emerson",
        "description": "A powerful call to trust yourself and own your unique journey.",
        "reading": False,
    },
    {
        "title": "The Art of War",
        "author": "Sun Tzu",
        "description": "Timeless strategy and discipline for life's biggest challenges.",
        "reading": False,
    },
])

st.session_state.setdefault("stories", {
    "The Gift of the Magi": (
        "O. Henry",
        "A loving young couple each sacrifice their most prized possession to surprise the other with a priceless gift.",
    ),
    "How Much Land Does a Man Need?": (
        "Leo Tolstoy",
        "A man's pursuit of more land becomes a lesson in ambition, contentment, and the true cost of desire.",
    ),
    "The Bet": (
        "Anton Chekhov",
        "In a wager, a banker and a prisoner discover the meaning of wealth and freedom across different lives.",
    ),
})

st.session_state.setdefault("quick_story", "")

if "sudoku" not in st.session_state:
    st.session_state.sudoku = {
        "solution": [
            [1, 2, 3, 4],
            [3, 4, 1, 2],
            [2, 1, 4, 3],
            [4, 3, 2, 1],
        ],
        "fixed": [
            [1, "", "", 4],
            ["", 4, "", ""],
            ["", "", 4, ""],
            [4, "", "", 1],
        ],
        "attempts": 0,
    }

if "scramble" not in st.session_state:
    word = random.choice(["FOCUS", "GROWTH", "RESILIENCE", "DISCIPLINE", "PATTERN"])
    st.session_state.scramble = {
        "word": word,
        "scrambled": " ".join(random.sample(list(word), len(word))),
        "guess": "",
        "attempts": 0,
        "score": 0,
        "message": "",
    }

if "secret_code" not in st.session_state:
    st.session_state.secret_code = {
        "code": "".join(str(random.randint(1, 4)) for _ in range(4)),
        "attempts": 0,
        "high_score": None,
        "history": [],
    }

st.session_state.setdefault("habits", [])
st.session_state.setdefault("habit_done", {})

# Sidebar navigation
st.sidebar.markdown("# Habit Builder")
selected_page = st.sidebar.radio(
    "Explore the dashboard",
    ["🌅 Daily Journal", "📚 Reading Nook", "🧠 Brain Training", "⚙️ Customization & Goals"],
    index=["🌅 Daily Journal", "📚 Reading Nook", "🧠 Brain Training", "⚙️ Customization & Goals"].index(st.session_state.nav),
)
st.session_state.nav = selected_page
st.sidebar.markdown("---")
with st.sidebar.expander("Today's momentum", expanded=True):
    st.metric(
        "Active habits",
        len(st.session_state.habits),
        delta=f"{sum(st.session_state.habit_done.get(idx, False) for idx in range(len(st.session_state.habits)))} done",
    )
    st.metric(
        "Books marked",
        sum(1 for book in st.session_state.books if book["reading"]),
    )
    st.metric("Brain score", st.session_state.scramble["score"])
st.sidebar.markdown("---")
st.sidebar.write("Designed for daily focus, mindful reading, and playful brain training.")

# Helper functions

def surprise_affirmation():
    st.session_state.journal["affirmation"] = random.choice(st.session_state.affirmations)


def toggle_book_reading(index):
    st.session_state.books[index]["reading"] = not st.session_state.books[index]["reading"]


def refresh_scramble():
    word = random.choice(["FOCUS", "GROWTH", "RESILIENCE", "DISCIPLINE", "PATTERN"])
    st.session_state.scramble.update({
        "word": word,
        "scrambled": " ".join(random.sample(list(word), len(word))),
        "guess": "",
        "message": "",
    })


def start_new_secret_code():
    st.session_state.secret_code.update({
        "code": "".join(str(random.randint(1, 4)) for _ in range(4)),
        "attempts": 0,
        "history": [],
    })


def check_sudoku():
    board = []
    complete = True
    for row in range(4):
        row_values = []
        for col in range(4):
            key = f"cell_{row}_{col}"
            value = st.session_state.get(key, "")
            if value == "":
                complete = False
                row_values.append(0)
            else:
                row_values.append(int(value))
        board.append(row_values)
    if not complete:
        return False, "Complete every empty cell with a number from 1 to 4."
    if board == st.session_state.sudoku["solution"]:
        return True, "Nice work! Your 4x4 Sudoku is correct."
    return False, "This looks close. Check each row and column for repeating numbers."

# Main page layout
st.markdown("# 🌿 Daily Habit Builder")

if selected_page == "🌅 Daily Journal":
    st.markdown("## Morning Intentions + Evening Reflection")
    left, right = st.columns(2)
    with left:
        st.markdown("### 🌞 Morning Intentions")
        st.text_area("What are you grateful for today?", value=st.session_state.journal["gratitude"], key="gratitude", height=120)
        st.text_area("How will you make today great?", value=st.session_state.journal["plan"], key="plan", height=120)
        st.text_input("Daily Affirmation", value=st.session_state.journal["affirmation"], key="affirmation")
        st.button("Surprise Me", on_click=surprise_affirmation)
    with right:
        st.markdown("### 🌙 Evening Reflection")
        st.text_area("What amazing things happened today?", value=st.session_state.journal["amazing"], key="amazing", height=120)
        st.text_area("What could I have done better?", value=st.session_state.journal["improve"], key="improve", height=120)
        st.info("Use this space to close your day with intention and insight.")
    if st.button("Save Journal Entry"):
        st.session_state.journal["entries"].append({
            "gratitude": st.session_state.gratitude,
            "plan": st.session_state.plan,
            "affirmation": st.session_state.affirmation,
            "amazing": st.session_state.amazing,
            "improve": st.session_state.improve,
        })
        st.success("Journal entry saved! Your daily habit story is growing.")
    if st.session_state.journal["entries"]:
        with st.expander("Review latest journal entry", expanded=False):
            latest = st.session_state.journal["entries"][-1]
            st.markdown(f"**Grateful for:** {latest['gratitude']}")
            st.markdown(f"**Today’s plan:** {latest['plan']}")
            st.markdown(f"**Affirmation:** {latest['affirmation']}")
            st.markdown(f"**Amazing:** {latest['amazing']}")
            st.markdown(f"**Improve:** {latest['improve']}")

elif selected_page == "📚 Reading Nook":
    st.markdown("## Book Recommendations & Quick Reads")
    st.markdown("Discover timeless books and enjoy a short story spark.")
    for idx, book in enumerate(st.session_state.books):
        left, right = st.columns([3, 1])
        with left:
            st.markdown(f"### {book['title']}")
            st.markdown(f"*{book['author']}*")
            st.write(book["description"])
        with right:
            label = "Mark as Reading" if not book["reading"] else "Reading"
            if st.button(label, key=f"book_{idx}"):
                toggle_book_reading(idx)
                if st.session_state.books[idx]["reading"]:
                    st.success(f"'{book['title']}' is now on your reading list.")
                else:
                    st.info(f"Removed '{book['title']}' from reading.")
    st.markdown("---")
    st.markdown("### ✨ Quick Reads")
    story_choice = st.selectbox("Choose a famous short story", ["Select a story"] + list(st.session_state.stories.keys()), key="story_choice")
    if st.button("Generate Story") and story_choice != "Select a story":
        author, summary = st.session_state.stories[story_choice]
        st.session_state.quick_story = f"**{story_choice}** by {author}\n\n{summary}"
    if st.session_state.quick_story:
        with st.expander("Story Preview", expanded=True):
            st.text_area("Read now", value=st.session_state.quick_story, height=220)

elif selected_page == "🧠 Brain Training":
    st.markdown("## Brain Training Arena")
    st.markdown("Play three mini-games designed for focus, pattern recognition, and fast thinking.")
    tabs = st.tabs(["Sudoku", "Word Scramble", "Secret Code"])
    with tabs[0]:
        st.markdown("### Sudoku Challenge")
        st.write("Fill the 4x4 board so each row and column contains digits 1 through 4.")
        for row in range(4):
            cols = st.columns(4)
            for col in range(4):
                key = f"cell_{row}_{col}"
                fixed_value = st.session_state.sudoku["fixed"][row][col]
                if fixed_value != "":
                    cols[col].selectbox("", options=[fixed_value], index=0, key=key, disabled=True, label_visibility="collapsed")
                else:
                    current = st.session_state.get(key, "")
                    options = ["", 1, 2, 3, 4]
                    index = options.index(current) if current in options else 0
                    cols[col].selectbox("", options=options, index=index, key=key, label_visibility="collapsed")
        if st.button("Check Solution", key="sudoku_check"):
            valid, message = check_sudoku()
            st.session_state.sudoku["attempts"] += 1
            if valid:
                st.balloons()
                st.success(message)
            else:
                st.warning(message)
        st.caption(f"Attempts: {st.session_state.sudoku['attempts']}")
    with tabs[1]:
        st.markdown("### Word Scramble")
        st.write("Unscramble the motivational word and earn points.")
        st.markdown(f"**Scrambled:** `{st.session_state.scramble['scrambled']}`")
        st.text_input("Your guess", key="guess_input")
        if st.button("Submit Guess", key="scramble_submit"):
            guess = st.session_state.guess_input.strip().upper()
            st.session_state.scramble["attempts"] += 1
            if guess == st.session_state.scramble["word"]:
                st.session_state.scramble["score"] += 10
                st.session_state.scramble["message"] = f"Correct! The word was {guess}. Score +10."
                refresh_scramble()
            else:
                st.session_state.scramble["message"] = "Not quite. Try again or refresh to get a new scramble."
        if st.session_state.scramble["message"]:
            st.info(st.session_state.scramble["message"])
        st.metric("Word Scramble Score", st.session_state.scramble["score"])
        st.caption(f"Attempts: {st.session_state.scramble['attempts']}")
    with tabs[2]:
        st.markdown("### Secret Code Game")
        st.write("Guess the 4-digit code. Digits range from 1 to 4.")
        st.text_input("Enter code", key="secret_guess")
        if st.button("Submit Code", key="secret_submit"):
            guess = st.session_state.secret_guess.strip()
            if len(guess) != 4 or not guess.isdigit() or any(d not in "1234" for d in guess):
                st.error("Use exactly 4 digits, each between 1 and 4.")
            else:
                st.session_state.secret_code["attempts"] += 1
                code = st.session_state.secret_code["code"]
                exact = sum(a == b for a, b in zip(guess, code))
                contains = sum(min(guess.count(d), code.count(d)) for d in set("1234"))
                st.session_state.secret_code["history"].append((guess, exact, contains))
                if guess == code:
                    st.success(f"You cracked it in {st.session_state.secret_code['attempts']} attempts!")
                    if st.session_state.secret_code["high_score"] is None or st.session_state.secret_code["attempts"] < st.session_state.secret_code["high_score"]:
                        st.session_state.secret_code["high_score"] = st.session_state.secret_code["attempts"]
                    st.balloons()
                    start_new_secret_code()
                else:
                    st.warning(f"{exact} correct positions, {contains} total correct digits.")
        if st.session_state.secret_code["history"]:
            with st.expander("Recent attempts", expanded=False):
                for attempt, exact, contains in st.session_state.secret_code["history"][-5:]:
                    st.write(f"{attempt} — {exact} in place, {contains} total")
        st.metric("Best Score", st.session_state.secret_code["high_score"] or "—")
        st.caption(f"Current attempts: {st.session_state.secret_code['attempts']}")

else:
    st.markdown("## Customization & Goals")
    st.markdown("Add habits, track completion, and see your daily progress.")
    with st.form("habit_form", clear_on_submit=True):
        habit_text = st.text_input("Add a New Habit", placeholder="Drink 3L Water, Meditate 10 mins")
        if st.form_submit_button("Add Habit") and habit_text.strip():
            st.session_state.habits.append(habit_text.strip())
            st.session_state.habit_done[len(st.session_state.habits) - 1] = False
            st.success(f"Added habit: {habit_text.strip()}")
    if st.session_state.habits:
        completed = 0
        for idx, habit in enumerate(st.session_state.habits):
            done = st.checkbox(habit, key=f"habit_{idx}", value=st.session_state.habit_done.get(idx, False))
            st.session_state.habit_done[idx] = done
            if done:
                completed += 1
        progress = int((completed / len(st.session_state.habits)) * 100)
        st.progress(progress)
        st.markdown(f"**{completed} / {len(st.session_state.habits)} habits completed**")
        if progress == 100:
            st.success("You're on fire! All habits completed today.")
    else:
        st.info("Add your first habit to build a momentum list.")
    goal1, goal2 = st.columns(2)
    goal1.metric("Total Habits", len(st.session_state.habits))
    goal2.metric("Completion", f"{progress if st.session_state.habits else 0}%")
    with st.expander("Goal-setting tips", expanded=False):
        st.write(
            "Keep your habits simple and consistent. Check off one small win at a time, "
            "then celebrate the progress at the end of each day."
        )
