# TP3 - Modbus TCP and RTU

![Modbus](https://img.shields.io/badge/Protocol-Modbus-00599C?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Wireshark](https://img.shields.io/badge/Wireshark-1679A7?style=flat-square&logo=wireshark&logoColor=white)

## Overview

Hands-on industrial communication experiments based on
a simulated pumping station (Pump P2).

This laboratory covers Modbus TCP communication,
packet-level protocol analysis, industrial register
mapping, CRC16 validation, fault handling and
industrial network security fundamentals.

## System Architecture

```mermaid
flowchart LR
    A[mbpoll Client] <-->|Modbus TCP| B[Pump P2 Simulator]
    C[Python Client] <-->|Modbus TCP| B
    A -.- D[Wireshark Analysis]
    C -.- D
    B --- E[Simulated Industrial Process]
```

## Development Environment

| Component | Configuration |
|---|---|
| Operating System | Ubuntu |
| Programming Language | Python |
| Modbus Library | Pymodbus 3.6.9 |
| Network Analyzer | Wireshark 4.2.2 |
| CLI Client | mbpoll |
| Server | localhost:5020 |
| Unit ID | 1 |

## Modbus Register Mapping

| Address | Reference | Parameter | Scaling |
|---|---|---|---|
| 0 | 40001 | Bearing temperature | 0.1 C |
| 1 | 40002 | Discharge pressure | 0.01 bar |
| 2 | 40003 | Flow rate | 0.1 m3/h |
| 3 | 40004 | Motor current | 0.1 A |
| 4 | 40005 | Pressure setpoint | 0.01 bar |
| 10-11 | 40011-40012 | Cumulative energy | Float32 BE |

Coil address 0 controls the simulated pump state.

## Implemented and Tested

- Holding Register reading and writing
- Continuous polling
- Coil-based pump control
- IEEE 754 Float32 decoding
- Big-endian and little-endian comparison
- MBAP header and PDU analysis
- Modbus exception detection
- CRC16 Modbus RTU validation
- Python JSON telemetry
- Automatic reconnection after server failure
- Controlled security experiment on a local simulator

## Protocol Analysis

| Function | Description |
|---|---|
| FC03 | Read Holding Registers |
| FC06 | Write Single Register |
| 0x83 | FC03 exception response |
| 0x02 | Illegal Data Address |

### Modbus TCP response analysis

*Local experimental evidence: Modbus response (`08b_modbus_read_response.png`).*

### Transaction ID validation

*Local experimental evidence: Transaction ID (`11_modbus_transaction_id.png`).*

## CRC16 Validation

The Modbus RTU CRC16 implementation was verified
against nine reference frames from the laboratory
course exercises.

Result: 9/9 reference tests passed.

*Local experimental evidence: CRC16 validation (`12b_modbus_crc16_td4_validation.png`).*

## Robust Python Client

The improved client implements:

- Modbus response validation using isError()
- Communication error detection
- Automatic reconnection
- JSON telemetry output
- Physical unit conversion
- Graceful connection shutdown

### Reconnection test

*Local experimental evidence: Automatic reconnection (`14b_modbus_auto_reconnection.png`).*

### Exception handling test

*Local experimental evidence: Exception handling (`15_modbus_python_exception_handling.png`).*

## Experimental Results

| Experiment | Result |
|---|---|
| Register reading | Passed |
| Pump stop and restart | Passed |
| Pressure setpoint modification | Passed |
| Float32 decoding | Passed |
| CRC16 reference tests | 9/9 passed |
| Server disconnection detection | Passed |
| Automatic reconnection | Passed |
| Modbus exception handling | Passed |

## Industrial Security

A controlled experiment on the local software simulator
demonstrated the absence of application-level
authentication in classic Modbus TCP.

Proposed countermeasures include:

- IT/OT network segmentation
- Industrial firewall filtering
- Authentication and encrypted communication
- Industrial intrusion detection and logging

These countermeasures were studied theoretically,
not deployed or experimentally validated.

## Reproduction

The instructor-provided pump simulator is required
for the original communication experiments.

All physical process values were software-generated.
No real industrial pump or PLC was controlled.

## Academic Context

Master's in Embedded Electronics and Industrial
Computing (2E2I), academic year 2026-2027.

This work is based on academic laboratory exercises.
Instructor-provided materials remain subject to
their original publication rights.
