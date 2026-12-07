"""Write the competition one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "import datetime as dt; start=dt.date(2026,12,7); end=dt.date(2026,12,31); print(sum((start+dt.timedelta(d)).weekday()<5 for d in range((end-start).days+1)))"

# Gate: the submitted text must be 1-500 UTF-8 characters, not only whitespace.
if not (1 <= len(LINE.encode("utf-8")) <= 500 and LINE.strip()):
    raise ValueError("entry line must be 1-500 non-whitespace UTF-8 characters")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(path, 0o644)
