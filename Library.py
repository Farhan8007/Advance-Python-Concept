class Item:
    stored_items = []

    def __init__(self, title):
        self.title = title
        Item.stored_items.append(self)


class Book(Item):
    pass  


num_books = int(input("How many books do you want to add? "))

for _ in range(num_books):
    title = input("Enter book title: ")
    Book(title)

print("\nStored Book Titles:")
for book in Item.stored_items:
    print(book.title)
