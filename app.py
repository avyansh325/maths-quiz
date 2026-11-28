import streamlit as st

st.set_page_config(page_title="Maths Quiz", page_icon="🧮", layout="centered")

st.title("🧮 Maths Quiz")
st.write("Welcome to my Maths Quiz!")

name = st.text_input("Enter your name", placeholder="Your name")

questions = [
    {
        "question": "A) What is 36 + 45?",
        "options": ["0", "150", "81"],
        "answer": "81",
    },
    {
        "question": "B) What is 63 - 5?",
        "options": ["56", "58", "None of the above"],
        "answer": "58",
    },
]

with st.form("maths_quiz"):
    st.subheader("Answer the questions")
    answers = []
    for i, question in enumerate(questions):
        selected = st.radio(
            question["question"],
            question["options"],
            index=None,
            key=f"question_{i}",
        )
        answers.append(selected)

    submitted = st.form_submit_button("Submit answers")

if submitted:
    if not name.strip():
        st.warning("Please enter your name before submitting.")
    elif any(answer is None for answer in answers):
        st.warning("Please answer both questions before submitting.")
    else:
        score = 0
        st.subheader(f"Results for {name.strip()}")
        for question, answer in zip(questions, answers):
            if answer == question["answer"]:
                score += 1
                st.success(f'{question["question"]} — Correct!')
            else:
                st.error(
                    f'{question["question"]} — Incorrect. '
                    f'The correct answer is {question["answer"]}.'
                )

        st.metric("Your score", f"{score} / {len(questions)}")
        if score == len(questions):
            st.balloons()
            st.write("Excellent work!")
        else:
            st.write("Good effort! Keep practising.")
