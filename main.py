import os
import shutil
from pathlib import Path

artwork = Path(__file__).with_name("artwork.jpg")
if not artwork.is_file():
    raise SystemExit(f"Missing artwork: {artwork}")
if not 1000 <= artwork.stat().st_size <= 1048576:
    raise SystemExit("artwork.jpg must be between 1000 and 1048576 bytes")

output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output.mkdir(parents=True, exist_ok=True)
entry = output / "entry.png"
shutil.copyfile(artwork, entry)
entry.chmod(0o644)
