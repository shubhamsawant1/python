with open("transcript.txt", "r") as f:
  content = f.read()
  print(content)

# Write file
with open("output.txt", "w") as f:
  f.write("Generated captions here")

# Read line by line
with open ("moments.txt", "r")as f:
  for line in f:
    print(line.strip())

# Check if file exits
import os
if os.path.exists("stream.mp4"):
  print("video found!")
else: 
  print("video not found")

#List files in directory
video_files = os.listdir("./videos")
print(video_files) #['stream1.mp4', 'stream2.mp4']