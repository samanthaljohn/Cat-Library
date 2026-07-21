#importing my classed from the files
from book import Book
from shelf import BookList, Shelf
from cat import Cat

def main():
    library = BookList("My Library")
    book_the_cat = Cat("Book", "Brown", "Fluffy")
 
    print("Hello! Welcome to Samantha's library... there is a lot to do here.")
 
    while True:
        choice = input("""
        What would you like to do?
        A - Add a book
        L - List my books
        R - Mark a book as read
        P - Pet Book
        T - Give Book a treat
        W - Where is Book?
        Q - Quit
        Your choice: """).strip().lower()
 
        if choice == "a":
            title = input("Title: ")
            author = input("Author: ")
            genre = input("Genre: ")
            try:
                pages = int(input("Page count: "))
            except ValueError:
                print(f"Please enter a positive whole number for page count. {title} was not added.")
                continue
            book = Book(title, author, genre, pages)
            library.add_book(book)
 
        elif choice == "l":
            print(library)
 
        elif choice == "r":
            title = input("Which book did you finish? ")
            found = False
            for book in library.booklist:
                if book.title.lower() == title.lower():
                    found = True
                    print(book.mark_as_read())
                    break
            if not found:
                print(f"Hmm, I couldn't find {title} in your library.")
                print(f"Maybe try adding the book first?")
 
        elif choice == "p":
            print(book_the_cat.pet())
 
        elif choice == "t":
            print(book_the_cat.give_treat())
 
        elif choice == "w":
            location = book_the_cat.where_is_book()
            print(location if location else "Book is nowhere to be found... spooky.")
 
        elif choice == "q":
            print("Sorry to see you go! Have a nice day!")
            break
 
        else:
            print("Hmm... I'm not sure what you mean. Please pick one of the letters above.")
 
if __name__ == "__main__":
    main()
