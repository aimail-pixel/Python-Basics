from argparse import ArgumentParser
from pathlib import Path

parser = ArgumentParser(description='Group filenames by stem and compare extensions.')
parser.add_argument("directory", type=Path, help="Folder to inspect")
folder = parser.parse_args().directory

groups = {}
try:
    for path in folder.iterdir():
        if path.is_file() and path.suffix:
            key = path.stem.casefold()
            groups.setdefault(key, []).append(path)
except OSError as error:
    parser.exit(1, f"Cannot read directory: {error}\n")

found = False
for stem, paths in sorted(groups.items()):
    extensions = {path.suffix.casefold() for path in paths}
    if len(extensions) > 1:
        names = sorted(path.name for path in paths)
        print(f"{stem}: {', '.join(names)}")
        found = True
if not found:
    print("No matching groups.")
