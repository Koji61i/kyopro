import sys
from pathlib import Path

for d in (Path(__file__).parent.parent / "lib").iterdir():
    if d.is_dir():
        sys.path.append(str(d))
