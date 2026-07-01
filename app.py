#import
import os
import json

#global
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, 'Karvand.json')


#json

data = {
    "bootcamp" : {
        "title" : "Karvand python   ",
        "year" : 2026
    },
    "karvands" : [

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
def load_data():
    with open (DATA_FILE, 'r') as file:
        data = json.load(file)
        return data   
#print(load_data())

def save_data(data= data, pth= DATA_FILE):
    with open(pth, 'w') as f:
        json.dump(data, f, indent=4)


def get_skills():
    
    skills = []

    while True:

        skill_name = input("Please enter skill name: ")
        level = input("Please enter skill level: ")

        while True:
            try:
                score = int(input("Enter skill score (0-100): "))

                if 0 <= score <= 100:
                    break
                else:
                    print("Error! Score must be between (0, 100).")
                    return

            except ValueError:
                print("Value Error!, try again")
                return

        skills.append({
            "name": skill_name,
            "level": level,
            "score": score
        })

        more = input("Add another skill? (y/n): ").lower()

        if more != "y":
            break

    return skills


def gen_id():

    data = load_data()
    if not data["karvands"]:
        return 1

    ids = []
    for karvand in data["karvands"]:
        ids.append(karvand["id"])
    return max(ids) + 1


def add():
    data = load_data()    

    new_karvand = {
        "id": gen_id() ,       
        "full_name": input("Please enter full name: "),
        "email": input("Please enter email: "),
        "city": input("Please enter your city: "),
        "education": {
            "degree": input("Enter your degree: "),
            "field": input("Enter your field: ")
        },
        "skills": get_skills()
    }

    data["karvands"].append(new_karvand)
    save_data(data)

def show():
    data = dict(load_data())['karvands'][0]
    #print(data)
    #print(type(data))
    for k, v in data.items():
        txt = (f'{k} - {v}')
        print(txt)



def search_karvand_by_id():
    data = load_data()
    #print(data)
    #print(type(data))
    try:
        user_id = int(input("Enter karvand id: "))
    except ValueError:
        print("Value Error! Please enter a number: ")
        return

    for karvand in data["karvands"]:
        if karvand["id"] == user_id:
            print(f"Full Name: {karvand['full_name']}")
            print(f"Email: {karvand['email']}")
            print(f"City: {karvand['city']}")
            print(f"Degree: {karvand['education']['degree']}")
            print(f"Field: {karvand['education']['field']}")

            for skill in karvand["skills"]:
                print(
                    f"skill:{skill['name']}, level:{skill['level']}, Score:{skill['score']}"
                )
            return

    print("Karvand with this ID was not found.")  


def execute():
    msg = '''
    Please Enter your choice:
    -Add
    -Show
    -Search by id
    -Search by skill
    -Edit
    -Delete
    -Report
    -Exit
    '''
    user_input = input(msg).lower()
    if user_input == 'add' :
        add()
    elif user_input == 'show':
        show()
    elif user_input == 'search by id':
        search_karvand_by_id()
        
while True:
    execute()