import  os

#Folder containing transcript
transcript_folder = "./transcripts"

#Get all files
files = os.listdir(transcript_folder)
print("Transcript files found:")
print(files)

#Keywords to detect
keywords = ["AI" , "captions" , "video"]

#Output report
report = ""

# Process each file
for file in files:

  #check only txt file
  if file.endswith(".txt"):

    file_path = f"{transcript_folder}/{file}"
    # print(file_path)
    #open file
    with open(file_path, "r") as f:
      content = f.read()

    print("\nProcessing:", file)

    #word count
    words = content.split()
    word_count = len(words)
    
    print("Total words: ", word_count)

    #Detect timestamp
    timestamps = []

    for word in words:
       if "[" in word and "]" in word:
         timestamps.append(word)

    print("Timestamp found: ", timestamps)

    # Detect keywords
    found_keywords = []

    for keyword in keywords:
      if keyword.lower() in content.lower():
        found_keywords.append(keyword) 

    print("keywords dectected: ", found_keywords)

    # add to report
    report += f"file: {file}\n"
    report += f"word count {word_count}\n"
    report += f" Timetamps: {timestamps}\n"
    report +=f"Keywords: {found_keywords}\n"
    report +="-" * 40 + "\n"
#save report
with open("./output/report.txt", "w") as f:
 f.write(report)

print("\nReport saved sucessfully!")