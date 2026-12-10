import os

LINE = "Because I said so, that's why. I said it to you 10,000 times, and you'll say it to your kids 10,000 more."

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
print(f"entry.txt: {len(LINE)} chars")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
