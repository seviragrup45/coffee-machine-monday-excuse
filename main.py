"""CLI entry point that emits the Monday coffee-machine excuse."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys

TARGET_DEFAULT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

EXCUSE_PARTS = (
    "Greg, every Sunday since 2021 you freeze my beans by half an onion.",
    "6:13 a.m. Monday, frost jams my burrs; I pull 2 of 14 bars.",
    "Enjoy your 7:02 onion crema.",
)


@dataclass(frozen=True)
class EntrySpec:
    """Immutable specification and validation rules for the submission."""

    text: str
    min_chars: int = MIN_CHARS
    max_chars: int = MAX_CHARS

    def verify(self) -> str:
        value = self.text
        if not value or value.strip() == "":
            raise ValueError("Entry cannot be empty or whitespace-only.")
        if "\n" in value or "\r" in value:
            raise ValueError("Entry must contain no line breaks.")
        size = len(value)
        if size < self.min_chars or size > self.max_chars:
            raise ValueError(
                f"Entry must be {self.min_chars}..{self.max_chars} chars, got {size}."
            )
        return value


def build_entry() -> EntrySpec:
    """Assemble the final single-line entry."""
    return EntrySpec(text=" ".join(EXCUSE_PARTS))


def resolve_destination(args: list[str]) -> Path:
    """Select argv[1] when supplied, otherwise fall back to /output/entry.txt."""
    return Path(args[1]) if len(args) >= 2 else TARGET_DEFAULT


def write_utf8_no_newline(destination: Path, content: str) -> None:
    """Ensure parent directory exists and write UTF-8 text without trailing newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(content)


def run(args: list[str]) -> int:
    payload = build_entry().verify()
    destination = resolve_destination(args)
    write_utf8_no_newline(destination, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
