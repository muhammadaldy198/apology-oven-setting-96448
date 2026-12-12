from pathlib import Path

LINE = "My smart oven learned my burnt toast by smell and now sets dinner to apology."

assert 1 <= len(LINE.encode("utf-8")) <= 240 and LINE.strip()
assert "\n" not in LINE and "\r" not in LINE
assert LINE.startswith("My smart oven")
assert LINE.endswith("sets dinner to apology.")
assert "burnt toast" in LINE and "by smell" in LINE and "apology" in LINE
assert "robot vacuum" not in LINE and "black socks" not in LINE
assert "cheese drawer" not in LINE and "fingerprint" not in LINE
assert "clean patch" not in LINE and "weekends off" not in LINE
assert "crew cut" not in LINE and "robot mower" not in LINE

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    print(LINE)
