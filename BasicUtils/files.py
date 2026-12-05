import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="List the files and folders in a directory."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="directory to list (defaults to the current working directory)",
    )
    args = parser.parse_args()

    directory = Path(args.path).expanduser()
    if not directory.is_dir():
        parser.error(f"not a directory: {directory}")

    try:
        entries = sorted(directory.iterdir(), key=lambda entry: entry.name.casefold())
    except OSError as error:
        parser.error(f"cannot list {directory}: {error}")

    for entry in entries:
        kind = "Folder" if entry.is_dir() else "File"
        print(f"{kind:6} {entry.name}")


if __name__ == "__main__":
    main()