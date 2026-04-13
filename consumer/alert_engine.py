def check_alerts(data):
    alerts = []

    if data['temperature'] > 38:
        alerts.append("High Fever")

    if data['heart_rate'] > 120:
        alerts.append("Tachycardia")

    if data['spo2'] < 90:
        alerts.append("Low Oxygen Level")

    if alerts:
        print(f"ALERT for {data['patient_id']}: {alerts}")
