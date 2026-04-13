class Movie:
    def __init__(self, title, director, release, genre):
        self.title = title
        self.director = director
        self.release = release
        self.genre = genre
    
    def display(self):
        print(f"Title : {self.title}")
        print(f"Director : {self.director}")
        print(f"Release : {self.release}")
        print(f"Genre : {self.genre}")
    
    def change_director(self, new_director):
        self.director = new_director
        

movie1 = Movie("Inception", "Christopher Nolan", "2010", "Sci-Fi")
movie2 = Movie("The Godfather", "Francis Ford Copploe", "1972","Crime")
movie3 = Movie("Parasite", "Bang Joon-ho", "2019", "Thriller")
print("______Movie List________")
print("")
movie1.display()
print("")
movie2.display()
print("")
movie3.display()
print("")
print("Changing Movie Director")
print("")
movie1.change_director("shokry sarhan")
movie1.display()
print("")
movie2.change_director("ahmed mazhar")
movie2.display()
print("")
movie3.change_director("Isamel Yassin")
movie3.display()
    