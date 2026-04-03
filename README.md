# 🏥 MediCare Hospital Management System

A colorful Hospital Management Website built with Python (Flask) + SQLite for DBMS.

## 📁 Project Structure
```
hospital_project/
├── app.py                  ← Main Python file (Flask app + database)
├── hospital.db             ← SQLite database (auto-created on first run)
├── requirements.txt
├── templates/
│   ├── base.html           ← Sidebar layout (shared by all pages)
│   ├── index.html          ← Dashboard with stats
│   ├── patients.html       ← Add / view patients
│   ├── doctors.html        ← Add / view doctors
│   ├── appointments.html   ← Book / view appointments
│   └── billing.html        ← Generate / view bills
└── static/
    └── css/
        └── style.css       ← All styles (colorful theme)
```

## 🚀 How to Run (Step by Step)

### Step 1 — Install Flask
Open VS Code terminal and type:
```
pip install flask
```

### Step 2 — Open the project folder in VS Code
File → Open Folder → select `hospital_project`

### Step 3 — Run the website
In VS Code terminal:
```
python app.py
```

### Step 4 — Open in browser
Go to: http://127.0.0.1:5000

---

## ✅ Features
- 📊 Dashboard with live counts
- 🧑‍⚕️ Patient Registration (add, view, delete)
- 👨‍⚕️ Doctor Management (add, view, delete)
- 📅 Appointment Booking (linked to doctors)
- 💳 Billing System (auto-calculates total)
- 💾 All data saved to real SQLite database
- 🎨 Colorful, responsive design
