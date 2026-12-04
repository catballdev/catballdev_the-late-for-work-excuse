"""Entry emitter for the make.fun Late-for-Work Excuse contest.

Reads the single-line competition entry from ``line.txt`` alongside this
script and writes its exact bytes to ``entry.txt`` inside the directory
configured by ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with mode
``0644``.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat an unset or empty MAKEFUN_OUTPUT_DIR as the default /output path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` deterministically into the output directory."""
    # Resolve relative to this script rather than CWD so out-of-tree grading works.
    src = Path(__file__).resolve().parent / "line.txt"
    content = src.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(content)
    # Ensure world-readable permissions regardless of the process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
