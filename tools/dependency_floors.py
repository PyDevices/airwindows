# SPDX-FileCopyrightText: 2026 Brad Barnett
#
# SPDX-License-Identifier: MIT
"""Sync the install guide with the audiodsp floor in requirements.txt."""

import argparse
from pathlib import Path

from packaging.requirements import Requirement

ROOT = Path(__file__).resolve().parents[1]
REQUIREMENTS = ROOT / "requirements.txt"
GUIDE = ROOT / "docs/get-started/install.md"
BEGIN = "<!-- Begin generated audiodsp floor -->\n"
END = "<!-- End generated audiodsp floor -->\n"


def audiodsp_floor() -> str:
    lines = [
        line.strip()
        for line in REQUIREMENTS.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(lines) != 1:
        raise ValueError("requirements.txt must list one audiodsp requirement")
    requirement = Requirement(lines[0])
    specifiers = list(requirement.specifier)
    if (
        requirement.name != "omnipython-audiodsp"
        or requirement.marker or requirement.extras or requirement.url
        or len(specifiers) != 1 or specifiers[0].operator != ">="
    ):
        raise ValueError("requirements.txt must specify omnipython-audiodsp>=VERSION")
    return specifiers[0].version


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="check the generated floor")
    mode.add_argument("--write", action="store_true", help="refresh the generated floor")
    args = parser.parse_args()
    try:
        floor = audiodsp_floor()
        original = GUIDE.read_text(encoding="utf-8")
        before, _, rest = original.partition(BEGIN)
        _, end, after = rest.partition(END)
        if not end or original.count(BEGIN) != 1 or original.count(END) != 1:
            raise ValueError("Install guide needs one generated audiodsp floor block")
        sentence = f"The effects require audiodsp {floor} or later on CPython and MicroPython."
        updated = f"{before}{BEGIN}{sentence}\n{END}{after}"
        if updated != original:
            if args.check:
                raise ValueError(
                    "Install guide has a stale audiodsp floor. "
                    "Run python tools/dependency_floors.py --write."
                )
            GUIDE.write_text(updated, encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Install guide matches audiodsp {floor} in requirements.txt.")


if __name__ == "__main__":
    main()
