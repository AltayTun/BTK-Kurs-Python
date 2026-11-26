myList=[1,2,3]
# myString=["my string"]
# print(len(myList))
# print(len(myString))
# print(type(myString))
# print(type(myList))

class Movie():
    def __init__(self,title,director,duration):
        self.title=title
        self.director=director
        self.duration=duration
        print("Movie objesi oluşturuldu")

    def __str__(self):
        return f"{self.title} by {self.director}"
    
    def __len__(self):
        return self.duration

    def __del__(self):
        print("Film objesi silindi")
        

m=Movie("Film adı","Yönetmen adı",120)

# print(str(myList))
# print(m)
print(len(myList))
print(len(m))
print(m)