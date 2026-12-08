from pathlib import Path
import sys


joke = Path("output/entry.txt").read_text(encoding="utf-8")
valid = len(joke) <= 280 and "\n" not in joke and "\r" not in joke

print(joke, end="" if joke.endswith("\n") else "\n")
print(f"chars={len(joke)} valid={valid}")
sys.exit(0 if valid else 1)
