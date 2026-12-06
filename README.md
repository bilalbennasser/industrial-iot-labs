<h1 align="center">Industrial IoT Labs</h1>

<p align="center">
  Industrial Communication | Sensor Simulation | IoT Systems
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/MQTT-660066?style=for-the-badge&logo=mqtt&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white">
  <img src="https://img.shields.io/badge/Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white">
</p>

<p align="center">
  <a href="https://github.com/bilalbennasser">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white">
  </a>
  <a href="https://www.linkedin.com/in/bilalbennasser">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white">
  </a>
</p>

## Overview

A collection of hands-on Industrial IoT laboratory projects
focused on industrial communication protocols, sensor data
processing, MQTT messaging and energy-efficient connected systems.

Developed as part of the Master's program in Embedded
Electronics and Industrial Computing (2E2I).

## System Architecture

```mermaid
flowchart LR
    A[Greenhouse 1 Simulator] -->|MQTT| C[Mosquitto Broker]
    B[Greenhouse 2 Simulator] -->|MQTT| C
    C --> D[MQTTX]
    C --> E[Python Monitoring Client]
    C --> F[MQTT Subscriber]
    E -.->|Commands| C
    C -.->|Commands| A
```

Network exchanges were also analyzed using Wireshark.

## Laboratory Projects

| Project | Description | Status |
|---|---|---|
| [TP0](TP0-environment/) | Linux and Docker environment | Completed |
| [TP1](TP1-mqtt/) | MQTT communication and protocol analysis | Tested |
| [TP2](TP2/) | Industrial sensor simulation and telemetry optimization | Tested in simulation |

## Technical Highlights

### MQTT Communication

- Publish/subscribe architecture
- Topic hierarchy and wildcard subscriptions
- QoS 0, QoS 1 and QoS 2
- Persistent sessions and retained messages
- Last Will and Testament (LWT)
- Packet-level analysis using Wireshark
- Python-based temperature monitoring

### Industrial Instrumentation

- 4-20 mA signal conversion
- Tank level estimation from 0 to 2 meters
- NAMUR NE 43 signal quality classification
- Invalid measurement handling
- Deadband filtering with a 2 cm threshold
- Periodic heartbeat every 60 seconds

### Energy Management

- ESP32 Deep Sleep principles
- RTC memory retention
- Theoretical battery autonomy modeling
- Active-time optimization analysis
- MQTT availability monitoring limitations

## Experimental Results

### Tank Telemetry Optimization

A 10-minute experiment was performed using simulated
sensor measurements and a local Mosquitto broker.

| Metric | Result |
|---|---:|
| Acquisition period | 3 seconds |
| Total acquisitions | 200 |
| Published messages | 196 |
| Received messages | 196 |
| Filtered acquisitions | 4 |
| Logged publication errors | 0 |
| Telemetry reduction | 2% |
| Extrapolated messages saved | 24/hour |

The limited traffic reduction is explained by the large
random variations of the simulated sensor signal.

A separate constant-level test validated deadband filtering
and the periodic heartbeat mechanism.

## Development Environment

| Category | Technologies |
|---|---|
| Operating System | Ubuntu |
| Virtualization | VMware |
| Containerization | Docker, Docker Compose |
| Messaging | MQTT, Eclipse Mosquitto |
| Programming | Python, Paho MQTT |
| Network Analysis | Wireshark |
| MQTT Client | MQTTX |

The wider laboratory environment also includes Node-RED,
InfluxDB, Telegraf and Grafana.

## Experimental Scope and Limitations

- MQTT communication was experimentally tested.
- Industrial sensor measurements were software-generated.
- ESP32 energy consumption and battery autonomy results
  are theoretical estimates.
- No physical ESP32 power measurements were performed.
- Wi-Fi optimization gains were not measured on hardware.

## Academic Context

- University: Chouaib Doukkali University, Morocco
- Program: Master's in Embedded Electronics and
  Industrial Computing (2E2I)
- Module: Connected Objects and Industrial
  Communication Networks
- Academic year: 2026-2027

## About the Author

**Bilal Bennasser**

Master's student in Embedded Electronics and Industrial
Computing, with a technical focus on embedded systems,
firmware development and Industrial IoT.

Technical interests:

- Embedded C/C++
- STM32 microcontrollers
- Real-Time Embedded Systems
- Industrial Communication Protocols
- Firmware Testing and Debugging

[GitHub](https://github.com/bilalbennasser) |
[LinkedIn](https://www.linkedin.com/in/bilalbennasser)

## Acknowledgments

This repository documents academic laboratory work
and personal technical contributions.

Original teaching materials and instructor-provided code
remain the property of their respective authors.
