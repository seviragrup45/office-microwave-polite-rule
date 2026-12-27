"""Generates the competition entry for One Polite Rule for the Office Microwave."""

from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True)
class SignEntry:
    """Immutable competition sign text with built-in format checks."""

    text: str
    default_target: Path = Path("/output/entry.txt")
    min_chars: int = 1
    max_chars: int = 160

    def verified_text(self) -> str:
        """Return the text after confirming all gate rules pass."""
        if not self.text or not self.text.strip():
            raise ValueError("Entry must not be empty or whitespace only.")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("Entry must be a single line with no trailing newline.")
        length = len(self.text)
        if length < self.min_chars or length > self.max_chars:
            raise ValueError(
                f"Entry length {length} outside allowed range {self.min_chars}..{self.max_chars}."
            )
        return self.text

    def publish(self, destination: Path | None = None) -> Path:
        """Write the verified UTF-8 entry without a trailing newline."""
        target = self.default_target if destination is None else destination
        payload = self.verified_text().encode("utf-8")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        return target


def build_entry() -> SignEntry:
    """Construct the final polished office microwave rule."""
    parts = (
        "One gentle rule: keep a lid on splatters and fish.",
        "Left past 16:45, our dear colleague's 12:04 mackerel",
        "is already down for a signed farewell card.",
    )
    return SignEntry(text=" ".join(parts))


def run(argv: tuple[str, ...]) -> int:
    """Entrypoint supporting an optional output path as argv[1]."""
    destination = Path(argv[1]) if len(argv) > 1 else None
    build_entry().publish(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(tuple(sys.argv)))
