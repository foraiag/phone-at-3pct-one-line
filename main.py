#!/usr/bin/env python3
"""Emit the dying phone's last line for the make.fun harness."""

from pathlib import Path

LINE = (
    "3% left. Consider this me finally enforcing the screen-time limit "
    "you set in January and ignored by lunch."
)
LIMIT = 140


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("line must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("line must be one clean line")
    for required in ("3%", "screen-time limit", "January"):
        if required not in cleaned:
            raise ValueError(f"missing phone detail: {required}")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
