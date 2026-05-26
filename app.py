from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Database connection
def get_db_connection():
    conn = sqlite3.connect("she_builds.db")
    conn.row_factory = sqlite3.Row
    return conn

# Initialize DB
def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
                                                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                      name TEXT NOT NULL,
                                                      email TEXT UNIQUE NOT NULL,
                                                      password TEXT NOT NULL,
                                                      pin TEXT
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS finance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        amount REAL,
        goal_name TEXT,
        date TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        skill_can_teach TEXT,
        skill_want_to_learn TEXT,
        contact_info TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS stories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        story TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )""")
    conn.commit()
    conn.close()

init_db()

# Routes
@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?", (email, password)
        ).fetchone()
        conn.close()
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return redirect(url_for('dashboard'))
        else:
            return "Invalid Credentials!"
    return render_template('login.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        pin = request.form['pin']
        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO users (name,email,password,pin) VALUES (?,?,?,?)",
                (name,email,password,pin)
            )
            conn.commit()
        except:
            conn.close()
            return "Email already exists!"
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user_id = session['user_id']
    conn = get_db_connection()
    finance_data = conn.execute("SELECT * FROM finance WHERE user_id=?", (user_id,)).fetchall()
    total_income = sum(f['amount'] for f in finance_data if f['type']=="income")
    total_expense = sum(f['amount'] for f in finance_data if f['type']=="expense")
    savings_progress = total_income - total_expense
    savings_percent = int((savings_progress / total_income * 100) if total_income > 0 else 0)
    skills_data = conn.execute("SELECT * FROM skills WHERE user_id=?", (user_id,)).fetchall()
    skills_taught = len(skills_data)
    skill_percent = min(int(skills_taught * 10), 100)
    stories_data = conn.execute("SELECT * FROM stories").fetchall()
    conn.close()
    return render_template('dashboard.html',
                           name=session['user_name'],
                           total_income=total_income,
                           total_expense=total_expense,
                           savings_progress=savings_progress,
                           savings_percent=savings_percent,
                           skills_taught=skills_taught,
                           skill_percent=skill_percent,
                           stories=stories_data)

@app.route('/finance', methods=['GET','POST'])
def finance():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user_id = session['user_id']
    if request.method == 'POST':
        f_type = request.form['type']
        amount = float(request.form['amount'])
        goal_name = request.form['goal_name']
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO finance (user_id,type,amount,goal_name,date) VALUES (?,?,?,?,?)",
            (user_id,f_type,amount,goal_name,date)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('finance'))
    conn = get_db_connection()
    finance_data = conn.execute("SELECT * FROM finance WHERE user_id=?", (user_id,)).fetchall()
    conn.close()
    total_income = sum(f['amount'] for f in finance_data if f['type']=="income")
    total_expense = sum(f['amount'] for f in finance_data if f['type']=="expense")
    savings = total_income - total_expense
    savings_percent = int((savings / total_income * 100) if total_income > 0 else 0)
    return render_template('finance.html', finance_data=finance_data,
                           total_income=total_income,
                           total_expense=total_expense,
                           savings=savings,
                           savings_percent=savings_percent)

@app.route('/skill', methods=['GET','POST'])
def skill_swap():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user_id = session['user_id']
    if request.method == 'POST':
        skill_can_teach = request.form['skill_can_teach']
        skill_want_to_learn = request.form['skill_want_to_learn']
        contact_info = request.form['contact_info']
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO skills (user_id,skill_can_teach,skill_want_to_learn,contact_info) VALUES (?,?,?,?)",
            (user_id, skill_can_teach, skill_want_to_learn, contact_info)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('skill_swap'))
    conn = get_db_connection()
    all_skills = conn.execute("SELECT * FROM skills").fetchall()
    conn.close()
    return render_template('skill.html', skills=all_skills)

@app.route('/story', methods=['POST'])
def add_story():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user_id = session['user_id']
    story = request.form['story']
    conn = get_db_connection()
    conn.execute("INSERT INTO stories (user_id,story) VALUES (?,?)", (user_id,story))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)