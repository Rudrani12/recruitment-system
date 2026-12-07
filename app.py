from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# MySQL Connection
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="recruitment_db"
    )

# Create Table
def init_db():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            skills VARCHAR(200),
            location VARCHAR(100),
            experience INT,
            status VARCHAR(50) DEFAULT 'Applied'
        )
    """)
    db.commit()
    db.close()

init_db()

# Home + Search & Filtering
@app.route('/', methods=['GET'])
def index():
    search_skill = request.args.get('skill', '')
    search_location = request.args.get('location', '')
    search_experience = request.args.get('experience', '')

    query = "SELECT * FROM candidates WHERE 1=1"
    params = []

    if search_skill:
        query += " AND skills LIKE %s"
        params.append(f"%{search_skill}%")
    if search_location:
        query += " AND location = %s"
        params.append(search_location)
    if search_experience:
        query += " AND experience >= %s"
        params.append(search_experience)

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(query, params)
    candidates = cursor.fetchall()
    db.close()
    return render_template('index.html', candidates=candidates)

# Add Candidate
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    email = request.form['email']
    skills = request.form['skills']
    location = request.form['location']
    experience = request.form['experience']

    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO candidates (name, email, skills, location, experience) VALUES (%s,%s,%s,%s,%s)",
                   (name, email, skills, location, experience))
    db.commit()
    db.close()
    return redirect(url_for('index'))

# Update Status - Shortlisted / Rejected
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    status = request.form['status']
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE candidates SET status=%s WHERE id=%s", (status, id))
    db.commit()
    db.close()
    return redirect(url_for('index'))

# Delete Candidate
@app.route('/delete/<int:id>')
def delete(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM candidates WHERE id=%s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)