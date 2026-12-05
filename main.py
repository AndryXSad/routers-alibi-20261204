#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one comedic line, spoken in the voice of a WiFi router,
explaining why it dropped the connection at exactly the wrong moment.

The line is written to <output_dir>/entry.txt, where output_dir is
MAKEFUN_OUTPUT_DIR when set, else /output (the sandbox default).
"""

import os

LINE = "".join(
    [
        "I cut you off the second your boss said 'quick question' ",
        "\u2014 that wasn't a crash, that was a rescue. You're welcome.",
    ]
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
