# Harini Reddy Katkam

import os
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from datasys.convert import (
    bin32_to_hex8,
    bin32_to_int32,
    clamp_int32,
    format_output,
    int32_to_bin32,
)


@pytest.mark.parametrize(
    "value, expected_bin, expected_hex",
    [
        (123, "00000000000000000000000001111011", "0x0000007B"),
        (0, "00000000000000000000000000000000", "0x00000000"),
        (-123, "11111111111111111111111110000101", "0xFFFFFF85"),
        (2147483647, "01111111111111111111111111111111", "0x7FFFFFFF"),
        (-2147483648, "10000000000000000000000000000000", "0x80000000"),
    ],
)
def test_core_conversions_in_range(value: int, expected_bin: str, expected_hex: str) -> None:
    assert int32_to_bin32(value) == expected_bin
    assert bin32_to_int32(expected_bin) == value
    assert bin32_to_hex8(expected_bin) == expected_hex


@pytest.mark.parametrize(
    "raw, expected_value, expected_overflow, expected_saturated",
    [
        (123, 123, 0, 0),
        (0, 0, 0, 0),
        (-123, -123, 0, 0),
        (2147483647, 2147483647, 0, 0),
        (-2147483648, -2147483648, 0, 0),
        (2147483648, 2147483647, 1, 1),
        (-2147483649, -2147483648, 1, 1),
    ],
)
def test_clamp_int32_required_cases(
    raw: int, expected_value: int, expected_overflow: int, expected_saturated: int
) -> None:
    value, overflow, saturated = clamp_int32(raw)
    assert value == expected_value
    assert overflow == expected_overflow
    assert saturated == expected_saturated


@pytest.mark.parametrize(
    "value",
    [123, 0, -123, 2147483647, -2147483648],
)
def test_format_output_required_formats(value: int) -> None:
    b = int32_to_bin32(value)
    assert format_output(value, "DEC") == str(value)
    assert format_output(value, "BIN") == b
    assert format_output(value, "HEX") == bin32_to_hex8(b)


def test_overflow_saturation_above_max_with_output() -> None:
    value, overflow, saturated = clamp_int32(2147483648)
    assert (value, overflow, saturated) == (2147483647, 1, 1)
    assert format_output(value, "HEX") == "0x7FFFFFFF"


def test_overflow_saturation_below_min_with_output() -> None:
    value, overflow, saturated = clamp_int32(-2147483649)
    assert (value, overflow, saturated) == (-2147483648, 1, 1)
    assert format_output(value, "BIN") == "10000000000000000000000000000000"


def test_bin32_validation_errors() -> None:
    with pytest.raises(ValueError):
        bin32_to_int32("1010")
    with pytest.raises(ValueError):
        bin32_to_hex8("0" * 31 + "2")


def test_cli_subprocess_dec_output() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH) + (
        os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else ""
    )
    result = subprocess.run(
        [sys.executable, "-m", "datasys.cli", "123", "DEC"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "value=123\noverflow=0\nsaturated=0\n"


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("123", 123),
        ("0", 0),
        ("-123", -123),
        ("+45", 45),
        ("  17  ", 17),
    ],
)
def test_parse_decimal_input_accepts_valid_signed_decimal(raw: str, expected: int) -> None:
    from datasys.convert import parse_decimal_input

    assert parse_decimal_input(raw) == expected


@pytest.mark.parametrize("raw", ["", " ", "12.3", "abc", "0x10", "--7", "+-3"])
def test_parse_decimal_input_rejects_invalid_values(raw: str) -> None:
    from datasys.convert import parse_decimal_input

    with pytest.raises(ValueError):
        parse_decimal_input(raw)


def test_cli_subprocess_bin_output() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH) + (
        os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else ""
    )
    result = subprocess.run(
        [sys.executable, "-m", "datasys.cli", "123", "BIN"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "value=00000000000000000000000001111011\noverflow=0\nsaturated=0\n"


def test_cli_subprocess_hex_output() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH) + (
        os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else ""
    )
    result = subprocess.run(
        [sys.executable, "-m", "datasys.cli", "123", "HEX"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "value=0x0000007B\noverflow=0\nsaturated=0\n"


def test_cli_subprocess_overflow_above_max() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH) + (
        os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else ""
    )
    result = subprocess.run(
        [sys.executable, "-m", "datasys.cli", "2147483648", "DEC"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "value=2147483647\noverflow=1\nsaturated=1\n"


def test_cli_subprocess_invalid_format_exits_nonzero() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH) + (
        os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else ""
    )
    result = subprocess.run(
        [sys.executable, "-m", "datasys.cli", "123", "BAD"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "usage:" in result.stderr
    assert "invalid choice" in result.stderr
