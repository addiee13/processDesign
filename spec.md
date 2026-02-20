# Task 1 — Data Systems Spec (32-bit Signed Conversions)
Developer name is Harini Reddy Katkam
Course: CSC 4210/6210 (Computer Architecture)  
Project: Processor Design Semester Project  
Task: 1 — Data Systems  
Language: Python (preferred)  
Deliverable: Source code + unit tests + instructions to run + GitHub link (allowed)

> This spec implements the system's number conversion logic and constraints for a 32-bit signed two’s complement machine.

---

## 1) Scope

Implement a command-line module that:
- Accepts **one signed decimal integer** per invocation
- Accepts **one output format selector** per invocation: `{DEC, BIN, HEX}`
- Produces:
  - Converted value in requested format
  - Overflow flag (0/1)
  - Saturated flag (0/1)

No binary/hex input is accepted; input is always decimal.

---

## 2) Definitions & Constants

### 32-bit signed range
- `MIN_INT32 = -2^31 = -2147483648`
- `MAX_INT32 =  2^31 - 1 = 2147483647`

### Internal representation
- Internal data model is **32-bit two’s complement**
- Internal binary strings must be **exactly 32 bits**

### Output formats
- `DEC`: signed decimal integer (e.g., `-12`)
- `BIN`: 32-bit binary string (e.g., `11111111111111111111111111110100`)
- `HEX`: 8-digit hexadecimal string (choose one style and keep consistent)
  - Example style A: `0xFFFFFFF4`
  - Example style B: `FFFFFFF4`

**Project decision (consistency):** Use `0x` prefix + uppercase 8 digits (e.g., `0xFFFFFFF4`).

---

## 3) Functional Requirements

### FR1 — Input
- Input value: one signed decimal integer string (e.g., `"123"`, `"-45"`, `"0"`)
- Output format selector: one of `{DEC, BIN, HEX}`

### FR2 — Processor Data Model
- 32-bit signed integer machine
- Two’s complement internal representation
- Range: `[MIN_INT32, MAX_INT32]`

### FR3 — Conversion (Internal)
Given decimal input `x`:
1. Convert `x` into a **32-bit two’s complement binary string**
2. The binary string must be **exactly 32 bits**
3. Store/operate internally only on this 32-bit representation

### FR4 — Range / Overflow Detection
During conversion, detect if input does not fit in signed 32-bit:
- Overflow if `x < MIN_INT32` OR `x > MAX_INT32`
- Output flag: `overflow = 1` if overflow occurred, else `overflow = 0`

### FR5 — Overflow Handling Policy (Saturation)
If overflow occurs, apply **saturation/clamping**, not wrap-around:
- If `x > MAX_INT32`, clamp internal value to `MAX_INT32`
- If `x < MIN_INT32`, clamp internal value to `MIN_INT32`
- Output flag: `saturated = 1` if clamping occurred, else `saturated = 0`

### FR6 — Output Formatting
From the final internal 32-bit value (after saturation if needed), produce output in the selected format:
- `DEC`: signed decimal
- `BIN`: 32-bit binary string
- `HEX`: 8-digit hex string (consistent style)

### FR7 — Status Output
Every invocation must return:
- `value_out` (in chosen format)
- `overflow` flag (0/1)
- `saturated` flag (0/1)

### FR8 — Unit Tests (Minimum Coverage)
Test suite must include:
- Positive value (e.g., `123`)
- Zero (`0`)
- Negative value (e.g., `-123`)
- Boundary values (`MAX_INT32`, `MIN_INT32`)
- Overflow values (`MAX_INT32 + 1`, `MIN_INT32 - 1`)

---

## 4) Input/Output Contract (CLI)

### Input
- One decimal integer per invocation
- One output format selector per invocation: `DEC|BIN|HEX`

### Output
- Printed output includes:
  - `value_out`
  - `overflow`
  - `saturated`

**Suggested output format (stable for testing):**

---

## 5) Non-Functional Requirements

- Must be written in Python
- Must include developer name in a comment at the beginning of each code file
- Must include instructions to run (README)
- Must include unit tests (pytest recommended)

---

## 6) Acceptance Checklist

- [ ] Parses signed decimal input
- [ ] Detects overflow correctly
- [ ] Applies saturation correctly
- [ ] Two’s complement conversion produces exactly 32-bit binary string
- [ ] Binary→hex produces exactly 8 hex digits (plus prefix)
- [ ] Binary→decimal returns correct signed decimal
- [ ] Output format selector works (`DEC`, `BIN`, `HEX`)
- [ ] Always prints status flags
- [ ] Unit tests cover FR8 cases
