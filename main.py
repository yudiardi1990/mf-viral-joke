from pathlib import Path


joke = Path("output/entry.txt").read_text(encoding="utf-8")
valid = len(joke) <= 280 and "\n" not in joke and "\r" not in joke

print(joke, end="" if joke.endswith("\n") else "\n")
print("VALID" if valid else "INVALID")
