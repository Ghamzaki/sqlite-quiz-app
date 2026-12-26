import os
from dotenv import load_dotenv
from flask import Flask, render_template, session, url_for, request, flash, redirect
import sqlite3
from quiz_data import quiz_questions
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY is not configured")

@app.route("/")
def home():
   return render_template("home.html")

@app.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm-password']

        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)

        try:
            with sqlite3.connect('database.db') as conn:
                cur = conn.cursor()
                cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
                conn.commit()

                flash('Registration successful! Please log in.', 'success')
                return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already registered. Try a different one.', 'danger')
            return redirect(url_for('register'))

    return render_template("register.html")


@app.route("/login", methods = ['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        with sqlite3.connect('database.db') as conn:
            cur = conn.cursor()
            cur.execute('SELECT password FROM users WHERE username = ?', (username,))
            user = cur.fetchone()
            #conn.close

        if user and check_password_hash(user[0], password):
            session['username'] = username
            flash('Login successful', 'success')
            return redirect(url_for('quiz'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template("login.html")


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))


@app.route('/quiz', methods = ['POST', 'GET'])
def quiz():
    if 'username' not in session:
        flash('Please log in to take the quiz.', 'warning')
        return redirect(url_for('login'))
     
    if request.method == 'POST':
        score = 0
        total = len(quiz_questions)
        answers = request.form.to_dict()
        
        for q_id, q_data in quiz_questions.items():
            if answers.get(q_id) == q_data['correct']:
                score += 1

        with sqlite3.connect('database.db') as conn:
            cur =conn.cursor()
            cur.execute('INSERT INTO quiz_results (username, score, total) VALUES (?, ?, ?)', (session['username'], score, total))
            conn.commit()
            return redirect(url_for('result'))
    
    return render_template('quiz.html', questions=quiz_questions)    

@app.route('/result')
def result():
    if 'username' not in session:
        flash('Please log in to view your results.', 'warning')
        return redirect(url_for('login'))

    username = session['username']
    #user_id = session['user_id']

    with sqlite3.connect('database.db') as conn:
        cur =conn.cursor()
        #user = cur.execute('SELECT username FROM users WHERE id = ?', (user,))
        cur.execute('SELECT score, total FROM quiz_results WHERE username = ?', (username,))
        results = cur.fetchall()

    return render_template('result.html', username=username, results=results)


if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG", "False").lower() == "true"
    )