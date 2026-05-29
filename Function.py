# Basic function 
def greet(name):
  return f"Hellow {name}!"
print(greet("Streamer")) #Output: Hellow Streamer!

# function with multiple parameters
def create_clip(video_path, start_time, duration):
  return {
    "source": video_path,
    "start": start_time,
    "length": duration
  }

clip = create_clip("stream.mp4", 120, 30)
print(clip) #output: {'source': 'stream.mp4', 'start':120, 'length':30}

# function with default values
def add_watermark(clip_path, watermark="Mychannel"):
  return f"{clip_path} (watermark: {watermark})"


print(add_watermark("clip.mp4"))
print(add_watermark("clip.mp4" , "skytech"))

# function that returns multiple values

def analyze_video(path):
  duration = 3600
  moments = 5
  return duration, moments #returns values as tuple(3600, 5)

total_time, total_moments = analyze_video("stream.mp4")#  tuple unpacking
print(f"Video is {total_time}s with {total_moments} moments")