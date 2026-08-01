#dictionary in python
# unordered,changeble

branch={
    "cse":"software",
    "ec":"mix",
    "mech":"hardware"
}
print(type(branch))
print(branch["cse"])
print(branch.get("civil","not found"))
print(branch.keys())
print(branch.values())

branch["civil"]="hard" #add
print(branch)
branch["cse"]="haeddd" #update
print(branch)         
branch.pop("mech")     #pop
print(branch)
branch.clear()
print(branch)

#HW
city={
    "bngluru":"dosa",
    "mysuru":"idli",
    "shmga":"roti",
    "hassan":"bisibelbat",
    "mandya":"chtney"
}
city["bidar"]="palav"
print(city)
city["bngluru"]="kara"
print(city)
city.pop("mandya")
print(city)
print(city.keys())
print(city.values())

#nested dictionary
frnd={
    "frnd1":{
        "name":"sanchi",
        "sub":"math",
        "food":"dosa"
    },
    "frnd2":{
        "name":"chiru",
        "sub":"kan",
        "food":"idli"
    }
}
print(frnd["frnd1"]["food"])