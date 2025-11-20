from flask import Flask, render_template, request, redirect, session, url_for, flash
import json, sqlite3, os

app = Flask(__name__)
app.secret_key = os.environ.get('CYBER_SECRET_KEY', 'cyber_secret_key')

DB_PATH = "cyber.db"

# --------------------- DATABASE -----------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            score INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

init_db()

# --------------------- HOME PAGE -----------------------
@app.route("/")
def home():
    return render_template("index.html")

# --------------------- REGISTER -----------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        u = request.form["username"].strip()
        p = request.form["password"].strip()
        if not u or not p:
            flash("Username and password required.")
            return redirect('/register')
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("INSERT INTO users(username,password) VALUES(?,?)", (u,p))
            conn.commit()
            flash("Account created! Login now.")
            return redirect("/login")
        except Exception as e:
            flash("Username already exists or error: {}".format(e))
        finally:
            conn.close()
    return render_template("register.html")

# --------------------- LOGIN ---------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"].strip()
        p = request.form["password"].strip()

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (u,p))
        data = cur.fetchone()
        conn.close()

        if data:
            session["user"] = u
            return redirect("/dashboard")
        else:
            flash("Invalid credentials!")
    return render_template("login.html")


# --------------------- DASHBOARD -----------------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")
    return render_template("dashboard.html", user=session["user"])

# --------------------- QUIZ -----------------------
@app.route("/quiz")
def quiz():
    with open("cyber_questions.json") as f:
        questions = json.load(f)
    return render_template("quiz.html", questions=questions)

# --------------------- QUIZ RESULT -----------------------
@app.route("/submit_quiz", methods=["POST"])
def submit_quiz():
    if "user" not in session:
        flash("Please login to submit quiz.")
        return redirect("/login")

    with open("cyber_questions.json") as f:
        questions = json.load(f)

    score = 0
    for q in questions:
        user_answer = request.form.get(q["question"])
        if user_answer and user_answer == q["answer"]:
            score += 1

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("UPDATE users SET score = score + ? WHERE username=?", (score, session["user"]))
    conn.commit()
    conn.close()

    return render_template("result.html", score=score, total=len(questions))

# --------------------- LESSONS -----------------------
@app.route("/lessons")
def lessons():
    return render_template("lessons.html")

# --------------------- LEADERBOARD -----------------------
@app.route("/leaderboard")
def leaderboard():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT username, score FROM users ORDER BY score DESC LIMIT 10")
    data = cur.fetchall()
    conn.close()
    return render_template("leaderboard.html", leaders=data)

# --------------------- LOGOUT ---------------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
