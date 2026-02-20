# Harini Reddy Katkam

MIN_INT32 = -2147483648
MAX_INT32 = 2147483647


def parse_decimal_input(s: str) -> int:
    return int(s.strip(), 10)


def clamp_int32(x: int) -> tuple[int, int, int]:
    if x > MAX_INT32:
        return MAX_INT32, 1, 1
    if x < MIN_INT32:
        return MIN_INT32, 1, 1
    return x, 0, 0


def int32_to_bin32(x: int) -> str:
    """Return the 32-bit two's complement bit pattern for an integer.

    The value is masked to 32 bits so the output is always exactly 32
    binary characters. This naturally yields correct two's complement
    representation for negative values.
    """
    return format(x & 0xFFFFFFFF, "032b")


def bin32_to_int32(b: str) -> int:
    """Interpret a 32-bit binary string as a signed two's complement int.

    Validation rules:
    - length must be exactly 32
    - only '0' and '1' characters are allowed

    If the most significant bit is 1, the value is negative and is
    converted by subtracting 2^32 from the unsigned interpretation.
    """
    if len(b) != 32 or any(ch not in "01" for ch in b):
        raise ValueError("binary input must be exactly 32 bits")
    u = int(b, 2)
    if u & 0x80000000:
        return u - (1 << 32)
    return u


def bin32_to_hex8(b: str) -> str:
    if len(b) != 32 or any(ch not in "01" for ch in b):
        raise ValueError("binary input must be exactly 32 bits")
    return "0x" + format(int(b, 2), "08X")


def format_output(value: int, fmt: str) -> str:
    fmt_u = fmt.upper()
    if fmt_u == "DEC":
        return str(value)
    b = int32_to_bin32(value)
    if fmt_u == "BIN":
        return b
    if fmt_u == "HEX":
        return bin32_to_hex8(b)
    raise ValueError("format must be one of DEC, BIN, HEX")
