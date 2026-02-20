# Harini Reddy Katkam

## Project Overview
This project implements a 32-bit signed two's complement converter for a Computer Architecture data systems task.

It accepts a decimal integer input, applies 32-bit signed machine rules, and outputs the result in one of these formats:
- `DEC`
- `BIN`
- `HEX`

The CLI also reports:
- `overflow` flag
- `saturated` flag

## 32-bit Signed Range Limits
- `MIN_INT32 = -2147483648`
- `MAX_INT32 = 2147483647`

Internal binary representation is always exactly 32 bits.

## Overflow and Saturation Policy
Overflow is detected when input is outside signed 32-bit range:
- `overflow = 1` if input `< -2147483648` or `> 2147483647`
- `overflow = 0` otherwise

Saturation (clamping) policy:
- If input `> MAX_INT32`, value is clamped to `2147483647`, `saturated = 1`
- If input `< MIN_INT32`, value is clamped to `-2147483648`, `saturated = 1`
- Otherwise, `saturated = 0`

## Setup: Virtual Environment
From project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install Pytest
```bash
pip install pytest
```

## Run CLI
Because source files are in `src/`, set `PYTHONPATH` to include it.

```bash
export PYTHONPATH=src
python -m datasys.cli <integer> <DEC|BIN|HEX>
```

## Example Runs
```bash
export PYTHONPATH=src
python -m datasys.cli 123 DEC
```

Output:
```text
value=123
overflow=0
saturated=0
```

```bash
python -m datasys.cli -123 BIN
```

Output:
```text
value=11111111111111111111111110000101
overflow=0
saturated=0
```

```bash
python -m datasys.cli 2147483648 HEX
```

Output:
```text
value=0x7FFFFFFF
overflow=1
saturated=1
```

## Run Tests
```bash
pytest
```

## Design Decisions
- The CLI uses two positional arguments (`<integer> <DEC|BIN|HEX>`) to keep invocation simple and grading-friendly.
- `argparse` enforces valid format choices up front, producing clear standard errors for invalid input.
- Output is fixed to three lines (`value`, `overflow`, `saturated`) for deterministic automated checking.
- Conversion logic is isolated in pure functions, while the CLI remains a thin I/O wrapper.
- Overflow handling uses saturation (not wrap-around) to match safe processor-boundary behavior in the spec.
