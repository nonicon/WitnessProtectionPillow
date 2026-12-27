"""Witness Protection Pillow writes the pillow's one-line complaint.

The entry is one sentence and nothing else: no links, no handles, no
personal details. It is written as UTF-8 text to entry.txt in the output
directory, which the grader provides as /output (a mount point) or through
the OUTPUT_DIR environment variable.
"""

import os
import shutil

LINE = (
    "After ten years of your drool, sweat, and midnight punches, "
    "I don't need fluffing \u2014 I need witness protection."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a mount
    # point, so it must never be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
