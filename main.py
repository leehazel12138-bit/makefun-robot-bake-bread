# The entry image was generated with an AI image model, then cropped/resized
# to the required 1024x1024 JPEG. This script verifies the output spec.
from PIL import Image
im = Image.open("entry.jpg")
assert im.size == (1024, 1024), im.size
print("entry.jpg", im.size, im.format)
