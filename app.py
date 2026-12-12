
import streamlit as st

st.set_page_config(
    page_title="Quiz Application",
    page_icon="📝",
    layout="centered"
)

questions = [
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": 2
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["List", "String", "Dictionary", "Integer"],
        "answer": 3
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["for", "if", "def", "return"],
        "answer": 1
    },
    {
        "question": "What is the result of 10 % 3?",
        "options": ["3", "1", "0", "10"],
        "answer": 2
    },
    {
        "question": "Which statement is used for a decision?",
        "options": ["append", "return", "if", "sort"],
        "answer": 3
    }
]

# Initialize quiz
if "number" not in st.session_state:
    st.session_state.number = 0
    st.session_state.score = 0
    st.session_state.answered = False

number = st.session_state.number

st.title("📝 QUIZ APPLICATION")
st.caption("Test your Python knowledge!")

if number < len(questions):

    q = questions[number]

    st.progress(number / len(questions))
    st.write(f"### Question {number + 1} / {len(questions)}")

    st.subheader(q["question"])

    selected = st.radio(
        "Choose your answer:",
        q["options"],
        index=None,
        key=f"choice_{number}"
    )

    if not st.session_state.answered:

        if st.button("Submit Answer"):
            if selected is None:
                st.warning("Please select an answer.")
            else:
                selected_number = q["options"].index(selected) + 1

                if selected_number == q["answer"]:
                    st.session_state.score += 1
                    st.session_state.feedback = "correct"
                else:
                    st.session_state.feedback = "wrong"

                st.session_state.answered = True
                st.rerun()

    else:

        if st.session_state.feedback == "correct":
            st.success("Correct! 🎉")
        else:
            correct_answer = q["options"][q["answer"] - 1]
            st.error(f"Wrong! Correct answer: {correct_answer}")

        if st.button("Next Question"):
            st.session_state.number += 1
            st.session_state.answered = False
            st.rerun()

else:

    st.success("Quiz Completed!")

    st.title(
        f"Your Score: {st.session_state.score} / {len(questions)}"
    )

    if st.button("Restart Quiz"):
        st.session_state.number = 0
        st.session_state.score = 0
        st.session_state.answered = False
        st.rerun()
