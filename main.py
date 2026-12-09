import os

LINE = "Professional door-opener: screams at the closed door, walks halfway in, sits down in the doorway, and judges me for closing it."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
