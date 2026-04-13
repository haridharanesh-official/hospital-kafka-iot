import random
import time

PATIENT_IDS = ["P101", "P102", "P103"]

def generate_vitals():
    return {
        "patient_id": random.choice(PATIENT_IDS),
        "temperature": round(random.uniform(36, 40), 2),
        "heart_rate": random.randint(60, 130),
        "spo2": random.randint(85, 100),
        "timestamp": time.time()
    }
