# Condition Based Monitoring (CBM) Pipeline

## Overview

This project implements a Condition Based Monitoring (CBM) system for industrial machine health monitoring using:

* Apache Kafka
* Apache Spark (Consumer Layer)
* InfluxDB
* Grafana
* SMTP Email Alerts

The system processes machine telemetry data, detects abnormal conditions, stores results in InfluxDB, visualizes them in Grafana, and sends alert notifications through email.

---

## Architecture

CSV Dataset
→ Kafka Producer
→ Kafka Topic
→ Spark Consumer
→ Fault Detection Logic
→ InfluxDB
→ Grafana Dashboard

↓

Email Alerts

---

## Monitored Parameters

The system monitors:

* Temperature
* Vibration
* Current R Phase
* Current Y Phase
* Current B Phase
* Power Consumption
* RPM

---

## Fault Detection Rules

### Overheat

Temperature > 80°C

### High Vibration

Vibration > 4 mm/s

### Current Imbalance

Max(Current) − Min(Current) > 20 A

### RPM Drop

RPM < 1430

---

## Alert Generation

When any abnormal condition is detected:

* Alert record is written into InfluxDB
* Email notification is sent
* Grafana dashboard updates automatically

---

## Dataset

Sample dataset contains telemetry records from Machine M1.

Example:

| Machine | Temp | Vibration | RPM  |
| ------- | ---- | --------- | ---- |
| M1      | 72   | 1.2       | 1450 |
| M1      | 82   | 2.5       | 1445 |
| M1      | 95   | 5.5       | 1420 |

---

## Technologies Used

* Python
* Apache Kafka
* InfluxDB 2.x
* Grafana
* SMTP Email Service
* Docker

---

## Results

The system successfully:

* Processes telemetry data
* Detects machine faults
* Generates 4 alert events
* Sends email notifications
* Stores telemetry and alerts in InfluxDB
* Visualizes alerts in Grafana dashboards

---

## Future Enhancements

* Real sensor integration
* Predictive maintenance using Machine Learning
* Anomaly detection models
* Multi-machine monitoring
* Cloud deployment
