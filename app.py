from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('recruitment.db')
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS candidates (id INTEGER PRIMARY KEY, name TEXT, email TEXT, skills TEXT, status TEXT)")
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('recruitment.db')
    c = conn.cursor()
    c.execute("SELECT * FROM candidates")
    data = c.fetchall()
    conn.close()
    return render_template('index.html', candidates=data)

@app.route('/add', methods=['POST'])
def add():
    conn = sqlite3.connect('recruitment.db')
    c = conn.cursor()
    c.execute("INSERT INTO candidates (name,email,skills,status) VALUES (?,?,?,?)",
              (request.form['name'], request.form['email'], request.form['skills'], request.form['status']))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)