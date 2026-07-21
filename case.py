#importing our classes of book and shelf to be able to access their methods
from book import Book
from shelf import Shelf

#creating a class that takes shelves as an attriubte and represents a book case
class Case:
    #initiating a book case object that has a list of shelves as attributes
    def __init__(self, case_number, shelves = None):
        self.case_number = case_number
        self.shelves = shelves if shelves is not None else []
    #string representation, formatted so that it returns something that looks like a book case
    def __str__(self):
        book_case = ""
        for shelf in self.shelves:
            book_case = book_case + f"  {shelf.shelf_name}: {shelf.book_titles()}\n"
        return (f"Book case {self.case_number}:  {book_case}")

