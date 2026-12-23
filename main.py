"""Write the one unsent text message to entry.txt in the output directory.

The message keeps the voice of a typed text: a lowercase greeting and no
closing period, exactly as it would sit in a drafts folder.
"""

import os
from pathlib import Path

MESSAGE = (
    "hey, I almost put you down as my emergency contact at the dentist "
    "today, three years after we stopped talking"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
