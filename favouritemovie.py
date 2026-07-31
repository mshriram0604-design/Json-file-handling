import json
movies = list()
for i in range(5):
    movie = dict()
    movie["name"] = str(input("Enter the name of the movie: "))
    movie["release year"] = int(input("Enter the year of release: "))
    print("Movie added")
    movies.append(movie)
with open("movies.json","w") as file:
    json.dump(movies,file,indent=4)
with open("movies.json","r") as file:
    data=json.load(file)
print(data)