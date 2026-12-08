import os
import sys


script_dir = os.path.dirname(os.path.abspath(__file__))
source_path = os.path.join(script_dir, "output", "entry.txt")
target_path = "/output/entry.txt"

with open(source_path, encoding="utf-8") as source:
    joke = source.read()

with open(target_path, "w", encoding="utf-8") as target:
    target.write(joke)

valid = len(joke) <= 280 and "\n" not in joke and "\r" not in joke
print(joke, end="" if joke.endswith("\n") else "\n")
print(f"chars={len(joke)} valid={valid}")
sys.exit(0 if valid else 1)
