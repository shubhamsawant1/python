import json

# create dictionary

data = {
  "moments":[
  {"time": 10, "score": 92},
  {"time": 50, "score": 85 }
],
"total": 2
}

#convert to Json string
json_string = json.dumps(data, indent= 2) # convert pyhon data into JSON text/string [ indent =2 > makes output look clean and readable]
print(json_string)

# save file [save json to file]
with open("moments.json", "w") as f: # create a JSON file for writing
  json.dump(data , f) # json.dump() - save JSON into file