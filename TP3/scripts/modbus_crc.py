"""Table-driven CRC-16/MODBUS implementation."""

POLYNOMIAL = 0xA001
INITIAL_VALUE = 0xFFFF


def build_table():
    """Generate a 16-entry lookup table."""
    table = []

    for index in range(16):
        value = index

        for _ in range(4):
            value = (
                (value >> 1) ^ POLYNOMIAL
                if value & 1
                else value >> 1
            )

        table.append(value)

    return tuple(table)


CRC_TABLE = build_table()


def crc16(data: bytes) -> int:
    """Calculate CRC-16/MODBUS as an integer."""
    crc = INITIAL_VALUE

    for byte in data:
        crc ^= byte

        crc = (crc >> 4) ^ CRC_TABLE[crc & 0x0F]
        crc = (crc >> 4) ^ CRC_TABLE[crc & 0x0F]

    return crc


def crc_bytes(data: bytes) -> bytes:
    """Return CRC bytes in Modbus RTU wire order."""
    return crc16(data).to_bytes(2, "little")


def append_crc(data: bytes) -> bytes:
    """Append CRC bytes to a payload."""
    return data + crc_bytes(data)


def verify_frame(frame: bytes) -> bool:
    """Check the CRC of a received frame."""
    if len(frame) < 4:
        return False

    return crc_bytes(frame[:-2]) == frame[-2:]


if __name__ == "__main__":
    request = bytes.fromhex("01 03 00 00 00 05")

    frame = append_crc(request)

    print("Request:", request.hex(" ").upper())
    print("CRC16:", crc_bytes(request).hex(" ").upper())
    print("Complete frame:", frame.hex(" ").upper())
    print("Valid CRC:", verify_frame(frame))
