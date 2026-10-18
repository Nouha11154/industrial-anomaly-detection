# 🏭 Industrial IoT Real-Time Anomaly Detection Pipeline

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-3.0-black?style=for-the-badge&logo=apachekafka)
![Docker](https://img.shields.io/badge/Docker-Containers-blue?style=for-the-badge&logo=docker)

Un pipeline d'ingénierie des données événementiel en temps réel simulant la collecte, l'analyse et l'alerte sur des flux de données télémétriques provenant de capteurs industriels IoT.

---

## 📐 Architecture du Projet

```text
[ Capteur IoT (Producer) ] 
         │
         ▼ (Stream de données)
[ Apache Kafka Cluster ] ── (Zookeeper Coordination)
         │
         ▼ (Consommation en temps réel)
[ Anomaly Engine (Consumer) ] ──(Temp > 100°C)──► [ Stockage Alerte (Local S3 Sink) ]