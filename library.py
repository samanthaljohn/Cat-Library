#import book to access the information in my book class
from book import Book
from shelf import BookList, Shelf

class Library:
    #initiate a library object that can take a list of books or a list of shelves of books as attributes
    def __init__(self, collection = None, cases = None):
        self.collection = collection if collection is not None else []
        self.cases = cases if cases is not None else []
    #create a function that can return a string, readable object of our library class
    def __str__(self):
        books = ", ".join(book.title for book in self.collection) if self.collection else "None"
        cases_str = "\n".join(str(case) for case in self.cases) if self.cases else "None"
        return f"Library:\nLoose books: {books}\nCases:\n{cases_str}"