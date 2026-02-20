# Harini Reddy Katkam

import argparse

from .convert import clamp_int32, format_output, parse_decimal_input


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("decimal")
    parser.add_argument("fmt", choices=["DEC", "BIN", "HEX"])
    args = parser.parse_args()

    try:
        x = parse_decimal_input(args.decimal)
    except ValueError:
        parser.error("decimal must be a valid base-10 integer")

    value, overflow, saturated = clamp_int32(x)
    value_out = format_output(value, args.fmt)

    print(f"value={value_out}")
    print(f"overflow={overflow}")
    print(f"saturated={saturated}")


if __name__ == "__main__":
    main()
