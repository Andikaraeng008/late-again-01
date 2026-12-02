import os

TEXT = "A pigeon stole my badge at the gate and security made me prove I work here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
