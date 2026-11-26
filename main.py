LINE = "Are you a Wi-Fi signal? Because I am only getting one bar and I have already lost the connection."

# The entry must be one line of 140 characters or fewer.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
assert "\n" not in LINE

import os

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

assert LINE == LINE.strip(), "line must not have leading or trailing whitespace"

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

# Read back and verify: a silent bad write must fail loudly, not ship an empty file.
with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
    written = f.read()
assert written == LINE, "entry.txt content does not match LINE"
