from PIL import Image, ImageChops
from pathlib import Path
#Discovered pathing issues caused by escape sequence \t being included in the directory
import hashlib

#img1 contains the original image and img2 contains image after some modifications
#img1 = Image.open(r"basic-Image-Forensics\test2.jpg")
#img2 = Image.open(r"basic-Image-Forensics\test3.jpg")

original_imagepath = Path("basic-Image-Forensics") / "test2.jpeg"
compare_imagepath = Path("basic-Image-Forensics") / "test3.jpeg"

#Function to compare data byte by byte
def comparison(data1, data2):

    #check the bigger file
    if len(data1) > len(data2):
        max_file = data1
        min_file = data2
    elif len(data2) > len(data1):
        max_file = data2
        min_file = data1
    else:
        max_file = data1
        min_file = data2

    #This breaks when max_file =/= min_file
    match_count = 0 #Counts equality
    for i in range(0, len(max_file)): 
        
        match_max = len(max_file) #Dynamically(lol) sets the higher value for comparison
        #print("Iter: ", i, " ", max_file[i], " and ", min_file[i]) Debug line because i'm a dumbass
        if max_file[i] == min_file[i]:
            match_count +=1
            #print("This is equal. Match count is now: ", match_count) Stupid debug line
        else:
            #print("This is not equal. Match count is now: ", match_count) Stupid debug line
            continue


    print("Matches: ", match_count)
    return (match_count/match_max)*100

#Set low chunk size for faster load times
chunk_size = 12

with open(original_imagepath, "rb") as f:
    bytes1 = f.read(chunk_size)
    bytes1 = str(bytes1)
    f.close()
    

with open(compare_imagepath, "rb") as f:
    bytes2 = f.read(chunk_size)
    bytes2 = str(bytes2)
    f.close()

print("Match Percentage: ", comparison(bytes1, bytes2))
print(bytes1)
print(bytes2)
    
#print data
#metadata = img1.info

#for i in metadata:

#    print(f"{i}: {metadata[i]}")