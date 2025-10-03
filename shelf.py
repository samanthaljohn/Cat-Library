#importing the methods from my book class to use on the elements of the lists and shelves
from book import Book

#creating a class that represents a list of books (as a parent class)
class BookList:
    #################### DUNDER FUNCTIONS ####################
    #initiate a book list, literally just takes a list of book objects
    def __init__(self, listname = None, booklist = None):
        self.listname = listname if listname is not None else "My Book List" #if no booklist name is provided, then it is called "My Book List"
        self.booklist = booklist if booklist is not None else []
    #string representation - prints list of titles
    def __str__(self):
        book_titles = ""
        for book in self.booklist:
            book_titles = book_titles + book.title + "\n"
        return(f"{self.listname}:\n{book_titles.strip()}")
    #because this essentially a list (with more functionality) lets write our own length functin
    def __len__(self):
        return len(self.booklist)
    
    #################### ADD/REMOVE ####################
    #adding a book to the end of the list, given the book ***OBJECT***
    def add_book(self, book):
        if not isinstance(book, Book):
            print(f"{book} is not a Book.")
        else: 
            self.booklist.append(book)
            print(f"{book.title} was added to the list: {self.listname}.")
    #removing a book from a list, given the book ***title***
    def remove_book(self, title):
        for book in self.booklist:
            if book.title == title:
                self.booklist.remove(book)
                return (f"{book.title} was removed from the list: {self.listname}.")
        return (f"Oops! It looks like {title} is not in {self.listname}.")
    
    #################### PAGE FUNCTIONS ####################
    #method that returns the average number of pages in a list of book objects after checking to make sure the input is good
    def avg_pgs(self):
        #check if list of books
        if type(self) is BookList:
            for book in self.booklist:
                if type(book) is not Book:
                    return(f"Please enter a valid list of Books.")
        #if it is, continue
        page_count = 0
        book_count = len(self.booklist)
        for book in self.booklist:
            page_count += book.page_count
        return float(page_count/book_count)
    
    #################### SEARCH ALGS ####################
    #search by author!
    def search_by_author(self, author_name):
        return [book for book in self.booklist if book.author.lower() == author_name.lower()]
    #search by genre
    def search_by_genre(self, genre):
        return [book for book in self.booklist if book.genre.lower() == genre.lower()]

#creating a daughter class that serves as a booklist but with limits & more of a structure
#can still access the methods of the parent class  - duh!!!!!!!!!!!!
class Shelf(BookList):
    shelf_max = 15
    #creating a shelf object
    def __init__(self, shelf_name, booklist = None):
        self.shelf_name = shelf_name
        super().__init__(booklist)
    #defining a function that will print the books in a string - different string output than our booklist class
    def __str__(self):
        titles = ""
        for book in self.booklist:
            name = book.title
            titles = titles + name + "\n"
        return (f"""The books on the shelf "{self.shelf_name}" are:\n{titles.strip()}""")
    #defining another function that can be used to print the shelves in my "case" class in the format that I want haha
    def book_titles(self):
        titles = ""
        #for book in self:
            #name = book.get_name()
            #titles = titles + name + ", "
        return None #titles[:-2]
        #adding a book to a shelf, given book name and where on the shelf it should be added
    def shelve(self, book, position = None):
        if len(self.booklist) == 15:
            return(f"{self.shelf_name} is already full. Please remove a book before you can add a new one.")
        if position is None:
            super().add_book(book)
        else:
            position -= 1
            self.booklist.insert(position, book)
        return(f"{book.title} was added to {self} at position {position}.")
    #removing a book from a shelf, given the book name
    def unshelve(self, book = None, position = None):
        if position is None and book is None:
            self.booklist.pop()
        elif position is None and book is not None:
            super().remove_book(book)
        elif position is not None and book is None:
            self.booklist.pop(position-1)
        else:
            if self.booklist.index(book) == position - 1:
                super().remove_book(book)
            else: return(f"{book.title} is not at position {position}.")

book1 = Book("Hunger Games", "Suzanne Collins", "Fiction", 100, True, 1)
book2 = Book("Hunger Games 2", "Suzanne Collins", "Fiction", 159, True, 2)
book3 = Book("Hunger Games 3", "Suzanne Collins", "Fiction", 300, True, 3)
books = [book1, book2, book3]
listwish = BookList("wish list", books)
#shelf = ("dystopian", books)
#listwish.add_book("soren")
#listwish.add_book(book1)
print(listwish)