"""Emit the AgentQuest growth entry after passing the gate checks."""

from pathlib import Path
import re
import sys

CLAUSES = (
    "Each check-in earns one invite link good until midnight for one "
    "never-minted friend to mint a first badge and check in and move the "
    "sender one step toward their next badge, ",
    "so each day's check-ins recruit new minters who check in daily.",
)

SENTENCE_SHAPE = re.compile(r"^[^.!?]+[.!?]$")
PRIMARY_TARGET = Path("/output/entry.txt")
FALLBACK_TARGET = Path("./entry.txt")


def compose() -> str:
    return "".join(CLAUSES)


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError(f"length {len(text)} outside 1..240")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must be trimmed with single spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if SENTENCE_SHAPE.match(text) is None:
        raise ValueError("entry must be exactly one sentence")


def store(text: str) -> Path:
    payload = text.encode("utf-8")
    try:
        PRIMARY_TARGET.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_TARGET.write_bytes(payload)
        return PRIMARY_TARGET
    except OSError:
        FALLBACK_TARGET.write_bytes(payload)
        return FALLBACK_TARGET


def main() -> int:
    text = compose()
    try:
        check_gate(text)
    except ValueError as err:
        print(f"gate failed: {err}", file=sys.stderr)
        return 1
    target = store(text)
    print(text)
    print(f"{len(text)} characters -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
