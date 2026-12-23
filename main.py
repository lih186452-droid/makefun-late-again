"""Write the one-line make.fun entry."""

from pathlib import Path

line = "At 8:15 I found a stranger's wallet. He had a photo of my wife. I waited for him."
assert len(line) <= 160
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
