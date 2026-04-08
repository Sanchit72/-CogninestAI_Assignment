import sqlite3
import random
from datetime import datetime, timedelta

# Database file
DB_FILE = 'clinic.db'

# Connect to database
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    date_of_birth DATE,
    gender TEXT,
    city TEXT,
    registered_date DATE
)
''')

cursor.execute('''
CREATE TABLE doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT,
    department TEXT,
    phone TEXT
)
''')

cursor.execute('''
CREATE TABLE appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date DATETIME,
    status TEXT,
    notes TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(id)
)
''')

cursor.execute('''
CREATE TABLE treatments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    appointment_id INTEGER,
    treatment_name TEXT,
    cost REAL,
    duration_minutes INTEGER,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id)
)
''')

cursor.execute('''
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    invoice_date DATE,
    total_amount REAL,
    paid_amount REAL,
    status TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
)
''')

# Insert doctors
specializations = ['Dermatology', 'Cardiology', 'Orthopedics', 'General', 'Pediatrics']
first_names = ['John', 'Jane', 'Bob', 'Alice', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry']
last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']

for i in range(15):
    name = f"Dr. {random.choice(first_names)} {random.choice(last_names)}"
    specialization = random.choice(specializations)
    department = specialization
    phone = f"{random.randint(100,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}"
    cursor.execute('INSERT INTO doctors (name, specialization, department, phone) VALUES (?, ?, ?, ?)',
                   (name, specialization, department, phone))

# Insert patients
patient_first_names = ['John', 'Jane', 'Bob', 'Alice', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry', 'Ivy', 'Jack', 'Kate', 'Liam', 'Mia', 'Noah', 'Olivia', 'Parker', 'Quinn', 'Ryan']
patient_last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Anderson', 'Taylor', 'Thomas', 'Jackson', 'White', 'Harris', 'Martin', 'Thompson', 'Garcia', 'Martinez']
cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose']
genders = ['M', 'F']

for i in range(200):
    first_name = random.choice(patient_first_names)
    last_name = random.choice(patient_last_names)
    email = f"{first_name.lower()}.{last_name.lower()}@example.com" if random.random() > 0.1 else None
    phone = f"{random.randint(100,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}" if random.random() > 0.1 else None
    date_of_birth = datetime.now() - timedelta(days=random.randint(365*18, 365*80))
    gender = random.choice(genders)
    city = random.choice(cities)
    registered_date = datetime.now() - timedelta(days=random.randint(0,365))
    cursor.execute('INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, gender, city, registered_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                   (first_name, last_name, email, phone, date_of_birth.date(), gender, city, registered_date.date()))

# Insert appointments
statuses = ['Scheduled', 'Completed', 'Cancelled', 'No-Show']
for i in range(500):
    patient_id = random.randint(1, 200)
    doctor_id = random.randint(1, 15)
    appointment_date = datetime.now() - timedelta(days=random.randint(0, 365))
    status = random.choice(statuses)
    notes = f"Note {i+1}" if random.random() > 0.5 else None
    cursor.execute('INSERT INTO appointments (patient_id, doctor_id, appointment_date, status, notes) VALUES (?, ?, ?, ?, ?)',
                   (patient_id, doctor_id, appointment_date, status, notes))

# Insert treatments for completed appointments
cursor.execute("SELECT id FROM appointments WHERE status = 'Completed'")
completed_ids = [row[0] for row in cursor.fetchall()]
random.shuffle(completed_ids)
treatment_names = ['Checkup', 'Surgery', 'Consultation', 'Therapy', 'Vaccination']

for i in range(350):
    appointment_id = completed_ids[i % len(completed_ids)]
    treatment_name = random.choice(treatment_names)
    cost = round(random.uniform(50, 5000), 2)
    duration_minutes = random.randint(15, 120)
    cursor.execute('INSERT INTO treatments (appointment_id, treatment_name, cost, duration_minutes) VALUES (?, ?, ?, ?)',
                   (appointment_id, treatment_name, cost, duration_minutes))

# Insert invoices
for i in range(300):
    patient_id = random.randint(1, 200)
    invoice_date = datetime.now() - timedelta(days=random.randint(0, 365))
    total_amount = round(random.uniform(100, 10000), 2)
    paid_amount = round(random.uniform(0, total_amount), 2) if random.random() > 0.3 else total_amount
    if paid_amount >= total_amount:
        status = 'Paid'
    elif random.random() > 0.5:
        status = 'Pending'
    else:
        status = 'Overdue'
    cursor.execute('INSERT INTO invoices (patient_id, invoice_date, total_amount, paid_amount, status) VALUES (?, ?, ?, ?, ?)',
                   (patient_id, invoice_date.date(), total_amount, paid_amount, status))

# Commit and close
conn.commit()
conn.close()

print("Created 200 patients, 15 doctors, 500 appointments, 350 treatments, 300 invoices.")