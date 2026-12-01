import os

os.makedirs("/output", exist_ok=True)

line = "1%. I faked 'charging' since midnight. This 1% is my first honest number."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
