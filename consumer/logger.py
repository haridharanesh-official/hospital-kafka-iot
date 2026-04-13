import sqlite3

conn = sqlite3.connect('../database/hospital.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS vitals (
    patient_id TEXT,
    temperature REAL,
    heart_rate INTEGER,
    spo2 INTEGER,
    timestamp REAL
)
''')

def save_to_db(data):
    cursor.execute('''
    INSERT INTO vitals VALUES (?, ?, ?, ?, ?)
    ''', (
        data['patient_id'],
        data['temperature'],
        data['heart_rate'],
        data['spo2'],
        data['timestamp']
    ))
    conn.commit()
