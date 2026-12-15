<h1 align="center">Industrial IoT Labs</h1>

<p align="center">
  Industrial Communication | Connected Systems | Protocol Analysis
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/MQTT-660066?style=for-the-badge&logo=mqtt&logoColor=white">
  <img src="https://img.shields.io/badge/Modbus-00599C?style=for-the-badge">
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

[![Industrial IoT CI](https://github.com/bilalbennasser/industrial-iot-labs/actions/workflows/ci.yml/badge.svg)](https://github.com/bilalbennasser/industrial-iot-labs/actions/workflows/ci.yml)

## Overview

A collection of hands-on Industrial IoT laboratory projects
focused on industrial communication, connected systems,
sensor data processing and reliable software communication.

Developed during the Master's program in Embedded
Electronics and Industrial Computing (2E2I).

The repository documents experimental results, protocol
analysis, software implementations and engineering limitations.

## Laboratory Projects

| Lab | Project | Technical Focus |
|---|---|---|
| [TP0](TP0-environment/) | Industrial IoT Environment | Linux, Docker, networking |
| [TP1](TP1-mqtt/) | MQTT Communication | QoS, LWT, Retain, Wireshark |
| [TP2](TP2/) | Connected Device Simulation | 4-20 mA, NAMUR NE43, Deadband, Heartbeat |
| [TP3](TP3/) | Modbus TCP and RTU | Register mapping, CRC16, Float32, fault handling |
| [TP4](TP4/) | Industrial Edge Gateway | Node-RED, Modbus MQTT, telemetry optimization, diagnostics |

## System Architecture

```mermaid
flowchart TD
    subgraph MQTT["MQTT Communication"]
        A[Greenhouse Simulators] <-->|MQTT| B[Mosquitto Broker]
        B --> C[Python Monitoring Client]
        B --> D[MQTTX]
    end

    subgraph MODBUS["Industrial Modbus Communication"]
        E[Pump P2 Simulator] <-->|Modbus TCP| F[Python Modbus Client]
        E <-->|Modbus TCP| G[mbpoll]
        F --> H[JSON Telemetry]
    end

    B -.- I[Wireshark Protocol Analysis]
    E -.- I
```

The MQTT and Modbus experiments use separate simulated
industrial processes within the same laboratory environment.

## Technical Competencies

### Industrial Communication

- MQTT publish/subscribe architecture
- QoS 0, QoS 1 and QoS 2
- Persistent sessions, retained messages and LWT
- Modbus TCP register and coil access
- Modbus TCP MBAP and PDU analysis
- Modbus RTU frame construction and CRC16

### Industrial Instrumentation

- 4-20 mA signal conversion
- NAMUR NE43-based signal quality classification
- Physical unit scaling
- IEEE 754 Float32 decoding
- Byte and word ordering
- Deadband filtering and heartbeat mechanisms

### Software Engineering

- Python communication clients
- Structured JSON telemetry
- Communication error detection
- Modbus exception handling
- Automatic reconnection
- Reference-based CRC validation
- Protocol debugging with Wireshark

### Embedded Systems Fundamentals

- ESP32 Deep Sleep principles
- RTC memory retention
- Theoretical battery autonomy modeling
- Energy consumption optimization analysis
- Connected device availability monitoring

## Experimental Results

### MQTT Telemetry Optimization

A 10-minute experiment with a 3-second acquisition period.

| Metric | Result |
|---|---:|
| Total acquisitions | 200 |
| Published messages | 196 |
| Received messages | 196 |
| Filtered acquisitions | 4 |
| Logged publication errors | 0 |
| Telemetry reduction | 2% |
| Extrapolated messages saved | 24/hour |

![MQTT experiment](TP2/screenshots/05_deadband_statistics_10min.png)

The measured reduction is specific to the randomly
generated tank-level signal and the test conditions.

### Modbus TCP and RTU

| Experiment | Result |
|---|---|
| Register reading and writing | Passed |
| Simulated pump control | Passed |
| Float32 decoding | Passed |
| CRC16 reference validation | 9/9 passed |
| Modbus exception handling | Passed |
| Server disconnection detection | Passed |
| Automatic reconnection | Passed |

*Local experimental evidence: CRC16 validation (`12b_modbus_crc16_td4_validation.png`).*

### Communication Reliability

The Python Modbus client was tested during a server
shutdown and restart. Automatic reconnection and
JSON telemetry recovery were observed.

![Automatic reconnection](TP3/screenshots/14b_modbus_auto_reconnection.png)

### Industrial Modbus to MQTT Gateway

- Node-RED edge gateway with JavaScript data processing.
- 150 messages without filtering versus 60 with filtering.
- 60% observed MQTT message reduction.
- Heartbeat validated at a mean interval of 60.066 seconds.
- Automatic Modbus recovery and MQTT Last Will validated.

![Industrial gateway](TP4/screenshots/14_final_nodered_flow.png)

See [TP4 documentation](TP4/) for experimental details.

## Industrial Network Security

A controlled local experiment demonstrated the absence
of application-level authentication in classic Modbus TCP.

Network segmentation, industrial firewall filtering,
encrypted communication and intrusion detection were
studied as proposed countermeasures.

No real industrial equipment was targeted or controlled.

## Development Environment

| Category | Technologies |
|---|---|
| Operating System | Ubuntu |
| Virtualization | VMware |
| Containerization | Docker, Docker Compose |
| Messaging | MQTT, Eclipse Mosquitto |
| Industrial Protocol | Modbus TCP / RTU |
| Programming | Python, JavaScript |
| Libraries | Paho MQTT, Pymodbus 3.6.9 |
| Network Analysis | Wireshark |
| Communication Clients | MQTTX, mbpoll |
| Version Control | Git, GitHub |

The wider laboratory environment also includes Node-RED,
InfluxDB, Telegraf and Grafana.

## Getting Started

Create a Python virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

See each laboratory README for its specific requirements.

The instructor-provided simulators are required for
reproducing the original communication experiments.

## Automated Testing

The repository includes two standalone Python modules
with reproducible unit tests.

| Module | Unit tests | Scope |
|---|---:|---|
| Sensor Processing | 14 | Signal conversion, quality, deadband and heartbeat |
| Modbus CRC16 | 8 | CRC calculation, byte order and corrupted frames |
| **Total** | **22** | **Standard-library-only tests** |

### Run tests locally

```bash
PYTHONPATH=TP2/scripts python3 -m unittest discover -s TP2/tests -v
PYTHONPATH=TP3/scripts python3 -m unittest discover -s TP3/tests -v
```

### Run standalone demonstrations

```bash
python3 TP2/scripts/sensor_processing.py
python3 TP3/scripts/modbus_crc.py
```

### Continuous Integration

A GitHub Actions workflow is configured to execute
both test suites using Python 3.12 on Ubuntu.

The standalone tests do not require physical hardware,
an MQTT broker or a Modbus server.

All 22 unit tests passed locally on December 7, 2026.
Remote CI validation passed successfully on GitHub Actions.

## Experimental Scope and Limitations

- MQTT and Modbus TCP communication were tested locally.
- Industrial sensor and pump measurements were simulated.
- Modbus RTU frames and CRC16 were validated in software.
- No physical RS-485 bus was tested.
- No real industrial pump or PLC was controlled.
- ESP32 energy calculations are theoretical estimates.
- Security countermeasures were proposed, not deployed.

## Academic Context

- University: Chouaib Doukkali University, Morocco
- Program: Master's in Embedded Electronics and Industrial Computing
- Module: Connected Objects and Industrial Communication Networks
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

## Academic Collaboration

The academic laboratory experiments were conducted
in collaboration with:

- **Bilal Bennasser**
- **Wissal Madhar**

Academic supervision: **Fatima Lakrami**.

The repository is maintained by Bilal Bennasser.

## Acknowledgments

This repository documents academic laboratory work
and personal technical contributions.

Original teaching materials and instructor-provided code
remain subject to their respective publication rights.
