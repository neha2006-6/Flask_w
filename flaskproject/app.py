from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- DATABASE CONNECTION ----------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()
        if user:
            session["username"] = username
            return redirect(url_for("quiz"))
        else:
            error = "Invalid username or password!"
    return render_template("login.html", error=error)

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = get_db()
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO users(username,password) VALUES (?,?)", (username, password))
            conn.commit()
            conn.close()
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            error = "Username already exists!"
    return render_template("register.html", error=error)

# ---------------- QUIZ ----------------
@app.route("/quiz")
def quiz():
    if "username" not in session:
        return redirect(url_for("login"))

    questions = [
        {"q": "Which language is used for web apps?", "options": ["Python", "Java", "JavaScript", "C++"], "answer": "JavaScript"},
        {"q": "Which of these is a Python data type?", "options": ["int", "float", "str", "All of the above"], "answer": "All of the above"},
        {"q": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "Home Tool Markup Language", "Hyperlinks Text Mark Language", "Hyper Tool Multi Language"], "answer": "Hyper Text Markup Language"},
        {"q": "Which is used for styling web pages?", "options": ["HTML", "CSS", "Python", "SQL"], "answer": "CSS"},
        {"q": "Which keyword is used for functions in Python?", "options": ["func", "def", "function", "define"], "answer": "def"},
        {"q": "Which operator is used for exponentiation in Python?", "options": ["^", "**", "%", "//"], "answer": "**"}
    ]
    return render_template("quiz.html", questions=questions)

# ---------------- RESULT ----------------
@app.route("/result", methods=["POST"])
def result():
    questions = [
        {"q": "Which language is used for web apps?", "options": ["Python", "Java", "JavaScript", "C++"], "answer": "JavaScript"},
        {"q": "Which of these is a Python data type?", "options": ["int", "float", "str", "All of the above"], "answer": "All of the above"},
        {"q": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "Home Tool Markup Language", "Hyperlinks Text Mark Language", "Hyper Tool Multi Language"], "answer": "Hyper Text Markup Language"},
        {"q": "Which is used for styling web pages?", "options": ["HTML", "CSS", "Python", "SQL"], "answer": "CSS"},
        {"q": "Which keyword is used for functions in Python?", "options": ["func", "def", "function", "define"], "answer": "def"},
        {"q": "Which operator is used for exponentiation in Python?", "options": ["^", "**", "%", "//"], "answer": "**"}
    ]

    score = 0
    for i, q in enumerate(questions):
        user_ans = request.form.get(f"q{i}")
        if user_ans == q["answer"]:
            score += 1

    if score == 6 or score == 5:
        message = f"Excellent! You scored {score}/6"
    elif score in [3, 4]:
        message = f"Good job! You scored {score}/6"
    else:
        message = f"Try Again! You scored {score}/6"

    return render_template("result.html", score=score, message=message)

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)