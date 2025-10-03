#creating a class that creates book objects
class Book:
    #################### DUNDER FUNCTIONS ####################
    #create the book object and the way it will be output in this program 
    def __init__(self, title, author, genre, page_count, read = False, rating = None):
        self.title = title
        self.author = author
        self.genre = genre
        self.page_count = page_count
        #would be useful if you were making a list of books you have read / liked
        self.read = read
        if rating != None and (rating > 5 or rating < 0):  #only updates the rating attribute if it is 0-5 stars
            self.rating = 0
        else: self.rating = rating
        #a series number attribute that can be added later, for organization purposes
        self.series_num = None
    #string form of the book
    def __str__(self):
        return f"{self.title}, written by {self.author}, is a {self.page_count} page {self.genre} book."
    
    #################### READ FUNCTIONS ####################
    #check if you have read a book:
    def has_read(self):
        if self.read:
            return f"You have read {self.title}!"
        else:
            return f"You haven't read {self.title} yet."
    #mark a book as read!
    def mark_as_read(self):
        self.read = True
        answer = input(f"You marked {self.title} as read. Would you like to add a rating to this book? (Yes or No?)\n")
        if answer.lower() == "yes":
            rating = float(input("Please enter a rating out of 5 stars:\n"))
            while True:
                try:
                    if rating >= 0 and rating <= 5:
                        self.rating = rating
                        print(f"{self.title} now has a rating of {rating} stars.\n")
                        break
                    else:
                        rating = float(input("Please enter a valid rating between 0 and 5:\n"))
                except (TypeError, ValueError):
                    rating = float(input("Please enter a valid rating between 0 and 5:\n"))
        else:
            return f"{self.title} has been marked as read."
    #mark a book as unread (for accidental markings):
    def mark_as_unread(self):
        self.read = False
        if self.rating is None:
            return f"{self.title} has been unmarked as read."
        else:
            self.rating = None
            return f"{self.title} has been unmarked as read and the rating has been removed!"
    #function that calculates how long it would take to read a book
    def time_to_read(self):
        #I took a test and found out that I can read 550 words per minute, and given that the average
        #book has about 300 words on a page, that means I can read 1.83 pages per minute
        minutes = self.page_count / 1.83
        return round(minutes / 60, 2) #we divide by 60 to get the time in hours
    
    #################### RATING FUNCTIONS ####################
    def update_rating(self, rating):
        if self.read == False:
            return f"You should probably read {self.title} before you rate it..."
        rating = float(rating)
        if 0 <= rating and rating <= 5:
            if self.rating == None:
                old_rating = 0
            else: old_rating = self.rating
            self.rating = rating
            return f"You updated the rating for {self.title} from {old_rating} stars to {self.rating} stars!"
        else: return f"Oops! Ratings must be between 0 and 5 stars."
    def check_rating(self):
        if self.rating == None:
            return f"Hmm... it looks like you haven't left a rating for {self.title} yet!"
        else: answer = input(f"You left {self.title} a {self.rating} star rating. Would you like to change it?(Yes or No)\n")
        if answer.lower() == "yes":
            rating = input(f"How many stars would you like to give {self.title}? (from 0-5)\n")
            return self.update_rating(rating)

book = Book("Hunger Games", "Suzanne Collins", "Fiction", 100)
# book.mark_as_read()
# print(book.update_rating(3))
# print(book.check_rating())