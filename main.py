from PIL import Image, ImageChops
import hashlib


img = Image.open(r"basic-Image-Forensics\test.jpg")

#print data
metadata = img.info

for i in metadata:

    print(f"{i}: {metadata[i]}")
