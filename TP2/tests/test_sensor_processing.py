"""Unit tests for industrial sensor processing."""

import unittest

from sensor_processing import (
    Measurement,
    convert_current,
    TelemetryFilter,
)


class TestSignalConversion(unittest.TestCase):

    def test_nominal_conversion(self):
        cases = [
            (4.0, 0.0),
            (8.0, 0.5),
            (12.0, 1.0),
            (16.0, 1.5),
            (20.0, 2.0),
        ]

        for current, expected in cases:
            with self.subTest(current=current):
                self.assertEqual(
                    convert_current(current),
                    Measurement(expected, "good")
                )

    def test_bad_quality(self):
        for current in [3.0, 3.6, 21.0, 22.0]:
            with self.subTest(current=current):
                self.assertEqual(
                    convert_current(current),
                    Measurement(None, "bad")
                )

    def test_uncertain_quality(self):
        for current in [3.61, 3.7, 20.51, 20.8]:
            with self.subTest(current=current):
                self.assertEqual(
                    convert_current(current),
                    Measurement(None, "uncertain")
                )

    def test_good_boundaries_and_clamping(self):
        self.assertEqual(
            convert_current(3.8),
            Measurement(0.0, "good")
        )
        self.assertEqual(
            convert_current(20.5),
            Measurement(2.0, "good")
        )

    def test_non_finite_values(self):
        for current in [
            float("nan"),
            float("inf"),
            float("-inf")
        ]:
            with self.subTest(current=current):
                self.assertEqual(
                    convert_current(current),
                    Measurement(None, "bad")
                )


class TestTelemetryFilter(unittest.TestCase):

    def setUp(self):
        self.f = TelemetryFilter(
            deadband=0.02,
            heartbeat=60.0
        )
        self.initial = Measurement(1.0, "good")

    def test_initial_publication(self):
        self.assertEqual(
            self.f.decision(self.initial, 0),
            "initial"
        )

    def test_below_deadband(self):
        self.f.record_publication(self.initial, 0)

        self.assertIsNone(
            self.f.decision(
                Measurement(1.019, "good"), 3
            )
        )

    def test_deadband_boundary(self):
        self.f.record_publication(self.initial, 0)

        for level in [1.020, 1.021, 0.980]:
            with self.subTest(level=level):
                self.assertEqual(
                    self.f.decision(
                        Measurement(level, "good"), 3
                    ),
                    "level_change"
                )

    def test_heartbeat(self):
        self.f.record_publication(self.initial, 0)

        self.assertIsNone(
            self.f.decision(self.initial, 59)
        )

        self.assertEqual(
            self.f.decision(self.initial, 60),
            "heartbeat"
        )

    def test_quality_change_priority(self):
        self.f.record_publication(self.initial, 0)

        self.assertEqual(
            self.f.decision(
                Measurement(None, "bad"), 60
            ),
            "quality_change"
        )

    def test_cumulative_variation(self):
        self.f.record_publication(self.initial, 0)

        self.assertIsNone(
            self.f.decision(
                Measurement(1.010, "good"), 3
            )
        )

        self.assertEqual(
            self.f.decision(
                Measurement(1.020, "good"), 6
            ),
            "level_change"
        )

    def test_unrecorded_publication(self):
        self.f.record_publication(self.initial, 0)

        sample = Measurement(1.030, "good")

        self.assertEqual(
            self.f.decision(sample, 3),
            "level_change"
        )

        # No successful publication was recorded.
        self.assertEqual(
            self.f.decision(sample, 6),
            "level_change"
        )

    def test_heartbeat_reset(self):
        self.f.record_publication(self.initial, 0)

        sample = Measurement(1.030, "good")
        self.f.record_publication(sample, 30)

        self.assertIsNone(
            self.f.decision(sample, 89)
        )

        self.assertEqual(
            self.f.decision(sample, 90),
            "heartbeat"
        )

    def test_constant_bad_quality(self):
        sample = Measurement(None, "bad")
        self.f.record_publication(sample, 0)

        self.assertIsNone(
            self.f.decision(sample, 3)
        )

        self.assertEqual(
            self.f.decision(sample, 60),
            "heartbeat"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
