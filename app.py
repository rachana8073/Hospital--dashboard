from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        disease TEXT
    )
    """)

    conn.commit()
    conn.close()

# Dashboard
@app.route("/")
def dashboard():
    

    conn = sqlite3.connect("hospital.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Total Patients
    cursor.execute("SELECT COUNT(*) FROM patients")
    patient_count = cursor.fetchone()[0]
    print("Patient Count =", patient_count)

    # Recent 5 Patients
    cursor.execute("SELECT * FROM patients ORDER BY id DESC LIMIT 5")
    recent_patients = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        patient_count=patient_count,
        recent_patients=recent_patients
    )

# Add Patient
@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        disease = request.form["disease"]

        conn = sqlite3.connect("hospital.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO patients(name, age, gender, disease) VALUES (?, ?, ?, ?)",
            (name, age, gender, disease)
        )

        conn.commit()
        conn.close()

        return "Patient saved successfully!"

    return render_template("add_patient.html")

# Patients List
@app.route("/patients")
def patients():
    conn = sqlite3.connect("hospital.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    all_patients = cursor.fetchall()

    conn.close()
    return render_template("patients.html", patients=all_patients)

if __name__ == "__main__":
    print("Current Folder:", os.getcwd())
    init_db()
    app.run(debug=True)
@app.route("/test")
def test():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    conn.close()

    return str(data)