import json
import os
import time
from kafka import KafkaConsumer

os.makedirs("s3_bucket_local", exist_ok=True)

consumer = KafkaConsumer(
    'industrial-sensors',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    api_version=(3, 0, 0),  # Version fixée : évite l'auto-détection du broker (erreur NoBrokersAvailable avec Kafka sous Docker)
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print(" En écoute des messages Kafka...")

for message in consumer:
    data = message.value
    print(f"Reçu : {data}")
    
    if data["temperature"] > 100:
        print(f"🔥 ANOMALIE DÉTECTÉE ! Température : {data['temperature']}°C")
        
        file_path = f"s3_bucket_local/alerte_{int(time.time())}.json"
        with open(file_path, "w") as f:
            json.dump(data, f)
        print(f"📁 Alerte sauvegardée dans le faux S3 : {file_path}")
