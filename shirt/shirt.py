import sys
import os
from PIL import Image, ImageOps

if len(sys.argv)<3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv)>3:
    sys.exit("Too many command-line arguments")

valid_extensions = [".jpg", ".jpeg", ".png"]
ext1 = os.path.splitext(sys.argv[1])[1].lower()
ext2 = os.path.splitext(sys.argv[2])[1].lower()

if ext2 not in valid_extensions:
    sys.exit("Invalid output")
if ext1 != ext2:
    sys.exit("Input and output have different extensions")
try:
    shirt = Image.open("shirt.png")
    with Image.open(sys.argv[1]) as input_img:
        input_img = ImageOps.fit(input_img, shirt.size)
        input_img.paste(shirt, shirt)
        input_img.save(sys.argv[2])
            
except FileNotFoundError:
    sys.exit("Input does not exist")
