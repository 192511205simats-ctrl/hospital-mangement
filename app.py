from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "hospital_secret_key"

DB_PATH = "hospital.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        phone TEXT,
        disease TEXT,
        room_no TEXT,
        admission_date TEXT,
        status TEXT DEFAULT 'Admitted'
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialization TEXT,
        phone TEXT,
        email TEXT,
        available_days TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT NOT NULL,
        doctor_name TEXT NOT NULL,
        date TEXT,
        time TEXT,
        reason TEXT,
        status TEXT DEFAULT 'Scheduled'
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS billing (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT NOT NULL,
        consultation_fee REAL DEFAULT 0,
        room_charges REAL DEFAULT 0,
        medicine_charges REAL DEFAULT 0,
        lab_charges REAL DEFAULT 0,
        total REAL DEFAULT 0,
        payment_status TEXT DEFAULT 'Pending',
        payment_date TEXT
    )''')

    conn.commit()
    conn.close()

# ─── HOME ────────────────────────────────────────────
@app.route("/")
def index():
    conn = get_db()
    patients_count = conn.execute("SELECT COUNT(*) FROM patients").fetchone()[0]
    doctors_count  = conn.execute("SELECT COUNT(*) FROM doctors").fetchone()[0]
    appt_count     = conn.execute("SELECT COUNT(*) FROM appointments").fetchone()[0]
    pending_bills  = conn.execute("SELECT COUNT(*) FROM billing WHERE payment_status='Pending'").fetchone()[0]
    conn.close()
    return render_template("index.html",
        patients_count=patients_count,
        doctors_count=doctors_count,
        appt_count=appt_count,
        pending_bills=pending_bills)

# ─── PATIENTS ────────────────────────────────────────
@app.route("/patients")
def patients():
    conn = get_db()
    rows = conn.execute("SELECT * FROM patients ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("patients.html", patients=rows)

@app.route("/patients/add", methods=["POST"])
def add_patient():
    d = request.form
    conn = get_db()
    conn.execute(
        "INSERT INTO patients (name,age,gender,phone,disease,room_no,admission_date,status) VALUES (?,?,?,?,?,?,?,?)",
        (d["name"], d["age"], d["gender"], d["phone"], d["disease"], d["room_no"], d["admission_date"], d.get("status","Admitted"))
    )
    conn.commit()
    conn.close()
    flash("Patient added successfully!", "success")
    return redirect(url_for("patients"))

@app.route("/patients/delete/<int:pid>")
def delete_patient(pid):
    conn = get_db()
    conn.execute("DELETE FROM patients WHERE id=?", (pid,))
    conn.commit()
    conn.close()
    flash("Patient record deleted.", "info")
    return redirect(url_for("patients"))

# ─── DOCTORS ─────────────────────────────────────────
@app.route("/doctors")
def doctors():
    conn = get_db()
    rows = conn.execute("SELECT * FROM doctors ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("doctors.html", doctors=rows)

@app.route("/doctors/add", methods=["POST"])
def add_doctor():
    d = request.form
    conn = get_db()
    conn.execute(
        "INSERT INTO doctors (name,specialization,phone,email,available_days) VALUES (?,?,?,?,?)",
        (d["name"], d["specialization"], d["phone"], d["email"], d["available_days"])
    )
    conn.commit()
    conn.close()
    flash("Doctor added successfully!", "success")
    return redirect(url_for("doctors"))

@app.route("/doctors/delete/<int:did>")
def delete_doctor(did):
    conn = get_db()
    conn.execute("DELETE FROM doctors WHERE id=?", (did,))
    conn.commit()
    conn.close()
    flash("Doctor record deleted.", "info")
    return redirect(url_for("doctors"))

# ─── APPOINTMENTS ─────────────────────────────────────
@app.route("/appointments")
def appointments():
    conn = get_db()
    rows = conn.execute("SELECT * FROM appointments ORDER BY id DESC").fetchall()
    doctors = conn.execute("SELECT name FROM doctors").fetchall()
    conn.close()
    return render_template("appointments.html", appointments=rows, doctors=doctors)

@app.route("/appointments/add", methods=["POST"])
def add_appointment():
    d = request.form
    conn = get_db()
    conn.execute(
        "INSERT INTO appointments (patient_name,doctor_name,date,time,reason,status) VALUES (?,?,?,?,?,?)",
        (d["patient_name"], d["doctor_name"], d["date"], d["time"], d["reason"], d.get("status","Scheduled"))
    )
    conn.commit()
    conn.close()
    flash("Appointment booked!", "success")
    return redirect(url_for("appointments"))

@app.route("/appointments/delete/<int:aid>")
def delete_appointment(aid):
    conn = get_db()
    conn.execute("DELETE FROM appointments WHERE id=?", (aid,))
    conn.commit()
    conn.close()
    flash("Appointment removed.", "info")
    return redirect(url_for("appointments"))

# ─── BILLING ─────────────────────────────────────────
@app.route("/billing")
def billing():
    conn = get_db()
    rows = conn.execute("SELECT * FROM billing ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("billing.html", bills=rows)

@app.route("/billing/add", methods=["POST"])
def add_bill():
    d = request.form
    c  = float(d.get("consultation_fee", 0))
    r  = float(d.get("room_charges", 0))
    m  = float(d.get("medicine_charges", 0))
    l  = float(d.get("lab_charges", 0))
    total = c + r + m + l
    conn = get_db()
    conn.execute(
        "INSERT INTO billing (patient_name,consultation_fee,room_charges,medicine_charges,lab_charges,total,payment_status,payment_date) VALUES (?,?,?,?,?,?,?,?)",
        (d["patient_name"], c, r, m, l, total, d.get("payment_status","Pending"), d.get("payment_date",""))
    )
    conn.commit()
    conn.close()
    flash(f"Bill generated! Total: ₹{total:.2f}", "success")
    return redirect(url_for("billing"))

@app.route("/billing/delete/<int:bid>")
def delete_bill(bid):
    conn = get_db()
    conn.execute("DELETE FROM billing WHERE id=?", (bid,))
    conn.commit()
    conn.close()
    flash("Bill deleted.", "info")
    return redirect(url_for("billing"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
