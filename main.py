"""Writes one excuse for missing the 9 AM call to /output/entry.txt."""

import os

LINE = (
    "Sorry I missed the 9 — I was rehearsing my update in the shower and the rehearsal ran long."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
