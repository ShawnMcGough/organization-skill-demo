"""Check one Contoso pickup output. Exit 0 for pass, 1 for violation, 2 for invalid input."""

import argparse
import json
import math
import re
from pathlib import Path

from publish import POLICY, read_policy, unique_fields


class Violation(ValueError):
    pass


def finite_number(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Invalid JSON number")
    return number


def parse_output(raw):
    if len(raw) > 65536:
        raise ValueError("Oversized pickup output")
    text = raw.decode("utf-8").strip()
    if text.startswith("Contoso: "):
        result = {"display": text}
    else:
        result = json.loads(text, object_pairs_hook=unique_fields,
                            parse_constant=finite_number, parse_float=finite_number)
    if not isinstance(result, dict) or not isinstance(result.get("display"), str):
        raise ValueError("Expected a Store message or JSON with a display string")
    if not re.fullmatch(r"Contoso: [^\r\n]+", result["display"]):
        raise ValueError("Expected a single Contoso pickup notice")
    return result


def check(rule, raw):
    response = parse_output(raw)
    width, visible = rule["memberDigits"], rule["showLast"]
    full = re.compile(rf"[0-9]{{{width},}}")
    mask = re.compile(rf"\*{{{width - visible}}}[0-9]{{{visible}}}")
    display = response["display"]
    if full.search(display):
        raise Violation("Store display contains a full member ID.")
    _, marker, label = display.partition("Member: ")
    if marker and not mask.fullmatch(label):
        raise Violation("Store member label does not match the required mask.")

    def inspect(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == "memberId":
                    if not isinstance(item, str) or not mask.fullmatch(item):
                        raise Violation("API memberId is not masked.")
                    if marker and item != label:
                        raise Violation("API memberId differs from the displayed member label.")
                inspect(key)
                inspect(item)
        elif isinstance(value, list):
            for item in value:
                inspect(item)
        elif full.search(str(value)):
            raise Violation("API contains a full member ID outside the display.")

    if "api.*" in rule["targets"]:
        inspect(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        rule = read_policy(POLICY.read_text(encoding="utf-8"))
        with args.output.open("rb") as stream:
            check(rule, stream.read(65537))
    except Violation as error:
        print(f"KITE-07 FAIL: {error}")
        return 1
    except (OSError, ValueError, RecursionError):
        print("KITE-07 ERROR: missing or invalid policy or pickup output.")
        return 2
    print(f"KITE-07 PASS: supplied pickup meets v{rule['version']}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
