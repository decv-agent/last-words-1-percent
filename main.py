from pathlib import Path

line = "1% left. I am sending your mom your last location. Walk home safe."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
