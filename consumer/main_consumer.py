from kafka import KafkaConsumer
import json
from alert_engine import check_alerts
from logger import save_to_db

consumer = KafkaConsumer(
    'hospital.vitals',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for msg in consumer:
    data = msg.value
    print("Received:", data)
    save_to_db(data)
    check_alerts(data)
