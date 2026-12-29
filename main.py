from PIL import Image
import hashlib



img = Image.open(r"basic-Image-Forensics\test.jpg")
metadata = img.info()
print(metadata)