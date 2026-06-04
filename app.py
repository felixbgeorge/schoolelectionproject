from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/admin', methods=['GET', 'POST'])
def admin():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if (username == 'felixgeorge' and password == 'fbgs') or (username == 'admin' and password == '12345'):

            return redirect('/dashboard')

        else:

            return render_template(
                'admin_login.html',
                error="Invalid Username or Password"
            )

    return render_template('admin_login.html')

@app.route('/user')
def user():
    return render_template('user_login.html')

@app.route('/check_voter', methods=['POST'])
def check_voter():

    student_name = request.form['student_name']
    roll = request.form['roll']
    class_name = request.form['class_name']

    conn = sqlite3.connect('database.db')

    cursor = conn.execute(
        "SELECT * FROM voters WHERE roll=? AND class_name=?",
        (roll, class_name)
    )

    existing_voter = cursor.fetchone()

    if existing_voter:

        conn.close()

        return render_template(
            'user_login.html',
            message="You Have Already Voted"
        )

    cursor = conn.execute(
        "SELECT * FROM candidates"
    )

    candidates = cursor.fetchall()

    conn.close()

    return render_template(
        'vote.html',
        candidates=candidates,
        student_name=student_name,
        roll=roll,
        class_name=class_name
    )

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    message = ""
    conn=sqlite3.connect('database.db')

    if request.method == 'POST':
        name = request.form['name']
        class_name = request.form['class_name']
        roll = request.form['roll']

        conn.execute(
            "INSERT INTO candidates (name, class_name, roll) VALUES (?, ?, ?)",
            (name, class_name, roll)
        )

        conn.commit()

        message = "Candidate added successfully"

    cursor = conn.execute("SELECT * FROM candidates")
    candidates = cursor.fetchall()

    conn.close()

    return render_template('admin_dashboard.html', message=message, candidates=candidates)

@app.route('/delete/<int:id>')
def delete_candidate(id):

    conn = sqlite3.connect('database.db')

    conn.execute(
        "DELETE FROM candidates WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/dashboard')


@app.route('/submit_vote', methods=['POST'])
def submit_vote():

    student_name = request.form['student_name']
    roll = request.form['roll']
    class_name = request.form['class_name']

    candidate_id = request.form['candidate_id']

    conn = sqlite3.connect('database.db')

    # Increase vote count
    conn.execute(
        "UPDATE candidates SET votes = votes + 1 WHERE id=?",
        (candidate_id,)
    )

    # Store voter
    conn.execute(
        "INSERT INTO voters(student_name, roll, class_name) VALUES (?, ?, ?)",
        (student_name, roll, class_name)
    )

    conn.commit()

    conn.close()

    return render_template(
        'user_login.html',
        message="Vote Submitted Successfully"
    )

if __name__ == '__main__':
    app.run(debug=True)