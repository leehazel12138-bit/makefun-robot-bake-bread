"""One Image entry: a friendly robot trying to bake bread.

The entry image was generated with an AI image model in a documentary
style referencing Tesla Optimus, then cropped and resized to the
required 1024x1024 JPEG (223887 bytes, under 1 MiB).
This script verifies the output spec.
"""

from PIL import Image


def main() -> None:
    im = Image.open("entry.jpg")
    assert im.size == (1024, 1024), im.size
    assert im.format == "JPEG", im.format
    print("entry.jpg", im.size, im.format)


if __name__ == "__main__":
    main()
