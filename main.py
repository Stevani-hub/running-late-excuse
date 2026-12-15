import os

# One-line entry: the funniest reason for running late today.
LINE = "I'm late because yesterday I put my keys in a safe place, and past me now refuses to testify where."
assert 1 <= len(LINE) <= 140

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
