from abc import ABC, abstractmethod

class MovieClassifier(ABC):
    @abstractmethod
    def add_movie(self):
        pass

    @abstractmethod
    def view_movies(self):
        pass

class SimpleClassifier(MovieClassifier):
    def __init__(self):
        self.movies = {}

    def add_movie(self):
        name = input("Movie name: ")
        genre = input("Genre: ").lower()
        self.movies.setdefault(genre, []).append(name)
        print(f"Added '{name}' to {genre}")

    def view_movies(self):
        genre = input("View movies by genre: ").lower()
        movies = self.movies.get(genre, [])
        if movies:
            print(f"Movies in {genre}: {', '.join(movies)}")
        else:
            print(f"No movies in {genre}")

def menu():
    classifier = SimpleClassifier()
    while True:
        choice = input("\n1. Add Movie\n2. View Movies\n3. Exit\nChoose: ")
        if choice == '1':
            classifier.add_movie()
        elif choice == '2':
            classifier.view_movies()
        elif choice == '3':
            break
        else:
            print("Invalid choice")

menu()
