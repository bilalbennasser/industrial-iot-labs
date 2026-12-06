# TP2 - Industrial Sensor Simulation

## Objective

Industrial sensor data processing, MQTT telemetry
optimization and theoretical energy consumption analysis.

## System Architecture

```mermaid
flowchart TD
    A[Simulated 4-20 mA Signal] --> B[Quality Validation]
    B --> C[Tank Level Conversion]
    C --> D[Deadband and Heartbeat]
    D --> E[Mosquitto Broker]
    E --> F[MQTT Subscriber]
```

## Signal Processing

- Simulated current range: 3-21 mA
- Nominal signal range: 4-20 mA
- Tank measurement range: 0-2 m
- NAMUR NE 43-based quality classification
- Invalid measurement handling
- Deadband threshold: 2 cm
- Heartbeat interval: 60 seconds

![Signal conversion](screenshots/02_cuve_4_20ma_namur.png)

## Deadband and Heartbeat Validation

![Heartbeat validation](screenshots/04_heartbeat_60s.png)

## Experimental Results

Ten-minute experiment with a 3-second acquisition period.

| Metric | Result |
|---|---:|
| Total acquisitions | 200 |
| Published messages | 196 |
| Received messages | 196 |
| Filtered acquisitions | 4 |
| Logged publication errors | 0 |
| Tank telemetry reduction | 2% |
| Extrapolated savings | 24 messages/hour |

![Experimental results](screenshots/05_deadband_statistics_10min.png)

The modest reduction is explained by the large random
variations of the simulated sensor signal.

## ESP32 Energy Analysis

Theoretical calculations based on:

- Battery capacity: 2000 mAh
- Active current: 120 mA
- Deep Sleep current: 10 uA
- Assumed active duration: 2 seconds

![Autonomy](screenshots/06_esp32_autonomy_calculation.png)

## Run the Energy Analysis

```bash
python3 scripts/autonomie_esp32.py
python3 scripts/optimisation_esp32.py
```

## Experimental Limitations

MQTT communication was tested with a real local broker.

Sensor measurements were software-generated.
ESP32 autonomy and Wi-Fi optimization results are
theoretical, not physical hardware measurements.

## Technical Skills

Industrial instrumentation, Python, MQTT telemetry,
signal quality validation, deadband filtering,
heartbeat mechanisms and energy modeling.
