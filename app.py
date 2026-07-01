#import
import os
import json

#global
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, 'Karvand.json')


#json

data = {
    "bootcamp" : {
        
    },
    "karvans" : [
        { "id" : 1,
         "full_name" : "",
         "email" : "",
         "city" : '',
         "education" : {
             "degree" : "",
             "field" : ""
         },
         "skills" :[
             {
                 "name" : "",
                 "level" : "",
                 "score" : 0
             }
         ]  
        },  
    ]
}


#create json file
def make_json_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(DATA_FILE):
        with open (DATA_FILE, 'w') as file:
            json.dump(data, file, indent=2)



make_json_dir()



#load data from json





