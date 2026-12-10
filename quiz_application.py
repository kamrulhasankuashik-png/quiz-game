
import tkinter as tk

# Quiz Questions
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

# Variables
score = 0
number = 0

# Main Window
root = tk.Tk()
root.title("Quiz Application")
root.geometry("600x500")
root.config(bg="#151925")
root.resizable(False, False)

# Title
tk.Label(
    root,
    text="QUIZ APPLICATION",
    font=("Arial", 22, "bold"),
    bg="#151925",
    fg="white"
).pack(pady=20)

# Question Number
progress = tk.Label(
    root,
    bg="#151925",
    fg="#A5B4FC"
)
progress.pack()

# Question
question = tk.Label(
    root,
    bg="#222B3D",
    fg="white",
    font=("Arial", 15, "bold"),
    wraplength=480,
    height=3
)
question.pack(fill="x", padx=35, pady=15)

# Answer Buttons
buttons = []

for i in range(4):
    button = tk.Button(
        root,
        bg="#222B3D",
        fg="white",
        font=("Arial", 12),
        width=35,
        pady=8
    )

    button.pack(pady=4)
    buttons.append(button)

# Feedback Message
feedback = tk.Label(
    root,
    bg="#151925",
    font=("Arial", 11, "bold")
)
feedback.pack(pady=8)


# Display Question
def show_question():

    question.config(text=questions[number]["question"])

    progress.config(
        text=f"Question {number + 1} / {len(questions)}"
    )

    feedback.config(text="")

    for i in range(4):
        buttons[i].config(
            text=f"{i + 1}. {questions[number]['options'][i]}",
            state="normal",
            command=lambda x=i + 1: check_answer(x)
        )


# Check Answer
def check_answer(answer):

    global score

    correct = questions[number]["answer"]

    if answer == correct:
        score += 1
        feedback.config(text="Correct!", fg="#22C55E")

    else:
        feedback.config(
            text="Wrong! Correct: " +
            questions[number]["options"][correct - 1],
            fg="#EF4444"
        )

    for button in buttons:
        button.config(state="disabled")

    root.after(2000, next_question)


# Move to Next Question
def next_question():

    global number

    number += 1

    if number < len(questions):
        show_question()

    else:
        question.pack_forget()
        progress.pack_forget()
        feedback.pack_forget()

        for button in buttons:
            button.pack_forget()

        result.config(text=f"Your Score: {score} / {len(questions)}")
        result.pack(pady=50)

        restart.pack(pady=10)
        exit_button.pack(pady=10)


# Restart Quiz
def restart_quiz():

    global score, number

    score = 0
    number = 0

    result.pack_forget()
    restart.pack_forget()
    exit_button.pack_forget()

    progress.pack()
    question.pack(fill="x", padx=35, pady=15)

    for button in buttons:
        button.pack(pady=4)

    feedback.pack(pady=8)

    show_question()


# Result Screen
result = tk.Label(
    root,
    bg="#151925",
    fg="#22C55E",
    font=("Arial", 22, "bold")
)

restart = tk.Button(
    root,
    text="Restart Quiz",
    bg="#6366F1",
    fg="white",
    command=restart_quiz,
    width=20,
    pady=10
)

exit_button = tk.Button(
    root,
    text="Exit",
    bg="#222B3D",
    fg="white",
    command=root.destroy,
    width=20,
    pady=10
)

# Start Quiz
show_question()

root.mainloop()
