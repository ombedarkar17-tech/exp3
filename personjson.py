import json
""""""""""""""""
food_rating = {"organic dog food" : 2, "human food" : 10}
json.dumps(food_rating)
print(food_rating)

person = { 
        "name" : "omkar",
        "isntall" : "True",
        "hobbies" : ["reading", "coding", "gaming"],
        "age" : 20,
        "address" : {
            "wrok" : "none",
            "home" : ["india","maharashtra"]
            },
                                      
    "friend" : [
        {
            "name" : "sachin",
            "hobbies" : ["reading", "coding", "gaming"],
        },
        {
            "name" : "sachin",
            "hobbies" : ["reading", "coding", "gaming"],
        }
    ]
}



with open("hello_person.json", mode = "w",encoding="utf-8") as write_file:
    json.dump(person, write_file)

"""""""""
#deserialization

json_var ="""
{
   
    "Country": {
        "name": "INDIA",
        "Languages_spoken": [
            {
                "names": ["Hindi", "English", "Bengali", "Telugu"]
            }
        ]
    }
}
"""

var = json.loads(json_var)
print(var)