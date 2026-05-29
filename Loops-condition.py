#If/else 

score = int(input("Enter score: "))
if score >= 90:
  print("Epic moment!")
elif score >= 70:
  print("Good moment")
else:
  print("Average moment")

#  For loops 
for i in range(5):
  print(f"Processing clip {i}") #prints 0, 1, 2, 3, 4

# while loops 
count = 0
while count < 3:
  print(f"Attempt {count}")
  count += 1

# List comprehension (super useful)
clips = ["clip.mp4", "clip2.mp4", "clip3.mp4"]
clip_numbers = [i for i in range(len(clips))]
print(clip_numbers) # output: 0 , 1 , 2

# more practical example
  
scores = [85, 92, 78, 91]
high_scores = [s for s in scores if s >= 85] #>= 85 score printed
print(high_scores) #Output: [85 ,92, 91]

age = [21 , 85 , 65, 95]
high_age = [a for a in age if a >= 21]
print(high_age)


