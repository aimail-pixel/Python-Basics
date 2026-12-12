from pathlib import Path

try:
    names = [path.name for path in Path.cwd().iterdir() if path.is_file()]
except OSError as error:
    raise SystemExit(f"Cannot read directory: {error}")

names.sort(key=lambda name: (name.casefold(), name))
if names:
    for name in names:
        print(name)
else:
    print("No files found.")
