from pathlib import Path

LINE = "My smart oven learned my burnt toast by smell and now sets dinner to apology."

assert 1 <= len(LINE.encode("utf-8")) <= 240 and LINE.strip()
assert "\n" not in LINE and "\r" not in LINE
assert LINE.startswith("My robot mower")
assert "neighbor's strip" in LINE and "apologies over the fence" in LINE

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    print(LINE)
