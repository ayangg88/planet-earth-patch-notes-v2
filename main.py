from pathlib import Path

# Keep the bounty entry to one deterministic UTF-8 line.
entry = "Patch: earthquakes now send a calendar invite. Declining the invite does not cancel the earthquake."
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(entry + "\n", encoding="utf-8")
