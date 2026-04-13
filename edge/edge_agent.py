from device_simulator import generate_vitals
from kafka_producer import send_data
import time

while True:
    data = generate_vitals()
    print("Edge Generated:", data)
    send_data(data)
    time.sleep(1)
