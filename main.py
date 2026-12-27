"""Final generator for the One Polite Rule for the Office Microwave entry."""

from pathlib import Path
import sys
from typing import NamedTuple

DEFAULT_DEST = Path("/output/entry.txt")
MIN_LEN = 1
MAX_LEN = 160


class MicrowaveSign(NamedTuple):
    """Structured sign copy composed from a rule lead and comic closing."""

    lead: str
    closing: str

    def render(self) -> str:
        return f"{self.lead} {self.closing}"

    def validate(self) -> str:
        content = self.render()
        if not content.strip():
            raise ValueError("Rendered entry must contain non-whitespace text.")
        if any(ch in content for ch in ("\r", "\n")):
            raise ValueError("Rendered entry must be a single line with no trailing newline.")
        size = len(content)
        if not (MIN_LEN <= size <= MAX_LEN):
            raise ValueError(f"Rendered entry length {size} is outside {MIN_LEN}..{MAX_LEN}.")
        return content

    def write_to(self, path: Path) -> Path:
        raw = self.validate().encode("utf-8")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return path


SIGN = MicrowaveSign(
    lead="Gentle rule: cover any dish that splatters or swims.",
    closing=(
        "Unclaimed since Tuesday's 12:04 lunch, "
        "our dear colleague's mackerel gets Friday's signed farewell card."
    ),
)


def cli(args: list[str]) -> int:
    destination = Path(args[0]) if args else DEFAULT_DEST
    SIGN.write_to(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv[1:]))
