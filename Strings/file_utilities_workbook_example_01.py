from argparse import ArgumentParser
from pathlib import Path

parser = ArgumentParser(description='Find the longest filename.')
parser.add_argument("directory", type=Path, help="Folder to inspect")
folder = parser.parse_args().directory

try:
    names = [p.name for p in folder.iterdir() if p.is_file()]
except OSError as error:
    parser.exit(1, f"Cannot read directory: {error}\n")

if names:
    length = max(len(name) for name in names)
    print(f"Longest filename ({length} characters):")
    for name in sorted(names):
        if len(name) == length:
            print(name)
else:
    print("No files found.")
