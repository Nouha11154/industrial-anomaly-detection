import json
import random
import time
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    api_version=(3, 0, 0),  # Version fixée : évite l'auto-détection du broker (erreur NoBrokersAvailable avec Kafka sous Docker)
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

print("🚀 Démarrage du Producteur IoT...")

while True:
    temperature = round(random.uniform(50.0, 115.0), 2)
    data = {
        "sensor_id": "sensor_01",
        "temperature": temperature,
        "status": "ALERTE" if temperature > 100 else "NORMAL"
    }
    
    producer.send('industrial-sensors', value=data)
    print(f"Donnée envoyée : {data}")
    time.sleep(2)
