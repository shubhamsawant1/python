# Lists (like array)

clips = ["clip1.mp4", "clip2.mp4", "clip3.mp4"]

clips.append("clip4.mp4") # add items

print(len(clips)) # Length: 4

print(clips[0]) #First element: clip.mp4
numberofClips = int(input("Enter how many clips you want to add: "))
for i in range(numberofClips):
    addClip = str(input("Enterclip: "))
    clips.append(addClip)
    


print(clips)

# Dictionaries (like objects/maps)

moment = {
    "timestamp": 120,
    "duration": 15,
    "score": 92,
    "type": "victory"
}
print(moment["timestamp"]) #output: 120

#List of dictionaries (common patten)

moments = [
    {"timestamp": 10, "score": 85},
    {"timestamp": 50, "score": 92},
    {"timestamp":100, "score": 78}
]

# loops through 
for moment in moments:
    print(f"moment at {moment['timestamp']}s with score {moment['score']}")
