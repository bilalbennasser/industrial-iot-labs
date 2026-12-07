"""Industrial sensor processing and telemetry filtering."""

from dataclasses import dataclass
from typing import Optional
from math import isfinite


@dataclass(frozen=True)
class Measurement:
    level: Optional[float]
    quality: str


def convert_current(current: float) -> Measurement:
    """Convert a 4-20 mA signal into a 0-2 m level."""

    # Reject invalid numerical values and fault signals.
    if not isfinite(current):
        return Measurement(None, "bad")

    if current <= 3.6 or current >= 21.0:
        return Measurement(None, "bad")

    # Uncertain signal quality.
    if current < 3.8 or current > 20.5:
        return Measurement(None, "uncertain")

    # Linear scaling and physical range limitation.
    level = (current - 4.0) / 8.0
    level = max(0.0, min(2.0, level))

    return Measurement(round(level, 3), "good")


class TelemetryFilter:
    """Stateful deadband and heartbeat filter."""

    def __init__(self, deadband=0.02, heartbeat=60.0):
        self.deadband = deadband
        self.heartbeat = heartbeat
        self.last_measurement = None
        self.last_time = None

    def decision(self, measurement, now):
        """Return a publication reason or None."""

        previous = self.last_measurement

        if previous is None:
            return "initial"

        # Never hide a change in signal quality.
        if measurement.quality != previous.quality:
            return "quality_change"

        # Force publication after the heartbeat interval.
        if now - self.last_time >= self.heartbeat:
            return "heartbeat"

        # Compare against the last published measurement.
        if measurement.level is not None and previous.level is not None:
            variation = round(
                abs(measurement.level - previous.level), 3
            )

            if variation >= self.deadband:
                return "level_change"

        return None

    def record_publication(self, measurement, now):
        """Update state after successful publication."""
        self.last_measurement = measurement
        self.last_time = now


if __name__ == "__main__":
    print("===== INDUSTRIAL SIGNAL CONVERSION =====")

    for current in [3.0, 3.7, 4.0, 8.0, 12.0,
                    16.0, 20.0, 20.8, 21.0]:
        result = convert_current(current)

        print(
            f"{current:5.1f} mA | "
            f"Level: {str(result.level):5} | "
            f"Quality: {result.quality}"
        )

    print("\n===== TELEMETRY FILTER DEMO =====")

    telemetry = TelemetryFilter()

    samples = [
        (0, 12.0),
        (3, 12.04),
        (6, 12.16),
        (9, 12.16),
        (66, 12.16),
        (69, 3.2),
    ]

    for now, current in samples:
        measurement = convert_current(current)
        reason = telemetry.decision(measurement, now)

        if reason:
            print(f"t={now:3}s | PUBLISH | {reason}")
            telemetry.record_publication(measurement, now)
        else:
            print(f"t={now:3}s | FILTER")
