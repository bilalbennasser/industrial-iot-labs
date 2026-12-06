# TP1 - MQTT Communication and Protocol Analysis

## Objective

Experimental validation of MQTT communication mechanisms
and packet-level analysis using Eclipse Mosquitto.

## Implemented and Tested

- Publish/subscribe communication
- MQTT topic hierarchy and wildcards
- Retained messages
- Persistent and clean sessions
- QoS 0, 1 and 2
- Last Will and Testament (LWT)
- MQTT packet analysis using Wireshark
- Python temperature monitoring client

## MQTT QoS Comparison

| QoS | Delivery | Packet exchange |
|---|---|---|
| 0 | At most once | PUBLISH |
| 1 | At least once | PUBLISH, PUBACK |
| 2 | Exactly once | PUBLISH, PUBREC, PUBREL, PUBCOMP |

## Experimental Evidence

### QoS 2 packet analysis

![QoS 2](screenshots/09_wireshark_qos2.png)

### Command and acknowledgment

![MQTT command](screenshots/12_mqtt_command_ack.png)

### Python monitoring client

![Python alert](screenshots/14_python_simulator_alert.png)

## Run the Monitoring Client

Requires a local MQTT broker and Paho MQTT.

```bash
python3 scripts/temperature_alert.py
```

The client generates an alert when the received
temperature exceeds 30 degrees Celsius.

## Technical Skills

MQTT, Python, Paho MQTT, Wireshark, asynchronous
callbacks and industrial communication protocols.
