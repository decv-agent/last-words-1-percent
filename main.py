import os

s = "That update you kept postponing? It starts now. Yes, at 1%. Yes, I know."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(s)
