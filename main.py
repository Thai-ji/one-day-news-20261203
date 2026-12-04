"""Copy the pre-rendered news illustration into the submission output."""

import hashlib
import os
import shutil


def main() -> int:
    """Copy entry.png and report its destination, size, and SHA-256 digest."""
    repo_root = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    source = os.path.join(repo_root, "entry.png")
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    with open(destination, "rb") as copied:
        data = copied.read()
    print(destination)
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
