# Create a dictionary that contain three dictionaries

myfamily = {
    "child1":{
        "name": "Guddu",
        "year": 2003
    },
    "child2": {
        "name": "Suman",
        "year": 2004
    },
    "child3": {
        "name": "Saiful",
        "year": 2002
    }
}

print(myfamily)


# Create three dictionaries, then create one dictionary that will contain the other three dictionaries
child1 = {
    "name": "Sayan",
    "year": 2003
}

child2 = {
    "name": "Suman",
    "year": 2004
}

child3 = {
    "name": "Saiful",
    "year": 2002
}

myfamily = {
    "child1": child1,
    "child2": child2,
    "child3": child3
}

print(myfamily)




# Access Items in Nested Dictionaries
myNewFamily = {
    "child1": {
        "name": "Sayan",
        "year": 2003
    },
    "child2": {
        "name": "Suman",
        "year": 2004
    },
    "child3": {
        "name": "Saiful",
        "year": 2002
    }
}

print(myNewFamily["child1"]["name"])  # Sayan
