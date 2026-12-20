"""Write one funny sentence about the backup plan for a dead Wi-Fi connection."""

import os
from pathlib import Path


LINE = (
    "When the Wi-Fi dies completely, I will restart the router, restart "
    "myself, then knock on the neighbor's door with snacks like a tiny "
    "ambassador requesting internet asylum."
)


def main() -> None:
    if not 1 <= len(LINE) <= 240 or LINE.count(".") != 1:
        raise ValueError("The entry must be one sentence within the limit.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
