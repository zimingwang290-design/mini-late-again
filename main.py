"""Writes the funniest single excuse for arriving late for a make.fun contest."""

import os
import pathlib

ENTRY_TEXT = 'A goose established a perimeter on the sidewalk outside my building, and I was not equipped to negotiate.'
MAX_CHARS = 140

assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS and bool(ENTRY_TEXT.strip()), (
    f"ENTRY_TEXT must be non-blank and between 1 and {MAX_CHARS} characters."
)

output_dir = pathlib.Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / 'entry.txt'

output_path.write_bytes(ENTRY_TEXT.encode('utf-8'))
output_path.chmod(0o644)

print(len(ENTRY_TEXT))
