"""One Image entry: a friendly robot trying to bake bread.

The entry image was generated with an AI image model in a documentary
style referencing Tesla Optimus, then cropped and resized to the
required 1024x1024 JPEG (223887 bytes, under 1 MiB).
This script copies it to /output/entry.png for the judge.
"""

import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(src, "/output/entry.png")
    print("entry.png", os.path.getsize("/output/entry.png"))


if __name__ == "__main__":
    main()
