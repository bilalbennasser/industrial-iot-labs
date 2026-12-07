"""Unit tests for CRC-16/MODBUS."""

import unittest

from modbus_crc import (
    crc16,
    crc_bytes,
    append_crc,
    verify_frame,
)


class TestModbusCRC(unittest.TestCase):

    def test_standard_check_value(self):
        self.assertEqual(crc16(b"123456789"), 0x4B37)

    def test_empty_input(self):
        self.assertEqual(crc16(b""), 0xFFFF)

    def test_wire_byte_order(self):
        self.assertEqual(
            crc_bytes(b"123456789"),
            bytes.fromhex("37 4B")
        )

    def test_rtu_read_request(self):
        request = bytes.fromhex("01 03 00 00 00 05")

        self.assertEqual(
            append_crc(request),
            bytes.fromhex("01 03 00 00 00 05 85 C9")
        )

    def test_valid_frame(self):
        frame = bytes.fromhex("01 03 00 00 00 05 85 C9")
        self.assertTrue(verify_frame(frame))

    def test_corrupted_payload(self):
        frame = bytes.fromhex("01 03 00 00 00 04 85 C9")
        self.assertFalse(verify_frame(frame))

    def test_corrupted_crc(self):
        frame = bytes.fromhex("01 03 00 00 00 05 85 C8")
        self.assertFalse(verify_frame(frame))

    def test_incomplete_frame(self):
        self.assertFalse(verify_frame(b""))
        self.assertFalse(verify_frame(b"\x01\x03"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
