import json
with open('geographic_sample.json',"r") as file:
    data=json.load(file)
    cities_data = data["cities"]
    citydict ={}
    for city in cities_data:
        cities = city["country"]
        if cities not in citydict:
            citydict[cities]=[]
        citydict[cities].append(city)
        city.pop("elevation")
        for cities, record in citydict.items():
            with open(f'{cities}.json',"w") as file:
                json.dump({"citydict":record},file,indent=4)      
