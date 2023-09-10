from pathlib import Path

p = Path("example.txt")
p.write_text("hello\nworld\n")

# line-by-line
with p.open() as f:
    for line in f:
        print(line.rstrip())

p.unlink()
