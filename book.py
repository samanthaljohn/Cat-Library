class Book:
    """
    Represents a Book object 
    
    Attributes: title, author, genre, page_count, 
    and optional attributes of read status and rating.
    """

    #################### DUNDER FUNCTIONS ####################

    def __init__(self, title, author, genre, page_count, read = False, rating = None):
        """
        Initialize a Book instance

        Parameters:
        title (str): Title of Book
        author (str): Author's first and last name
        genre (str): Book genre
        page_count (int): Number of pages
        read (bool): Represents read status. Defaults to False
        rating (float): Rating, from 0-5. Defaults to None
        """
        self.title = title
        self.author = author
        self.genre = genre
        self.page_count = page_count
        self.read = read

        if rating is not None and (rating > 5 or rating < 0):  #only updates the rating attribute if it is 0-5 stars
            self.rating = 0
        else: self.rating = rating


    def __str__(self):
        """
        Returns a string form of a Book instance that displays, the title, 
        author, page count, and genre.
        """
        return f"{self.title}, written by {self.author}, is a {self.page_count} page {self.genre} book."
    
    #################### READ FUNCTIONS ####################

    def has_read(self):
        """
        Returns the read status of a book in string form
        """
        if self.read:
            return f"You have read {self.title}!"
        else:
            return f"You haven't read {self.title} yet."

    def mark_as_read(self):
        """
        Sets a Book's read status to true.
        Prompts user to add rating for book.
        Returns an updated read status and rating (if added).
        """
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

    def mark_as_unread(self):
        """
        Mark a book as unread and return a string status.
        Remove rating if present.
        """
        self.read = False
        if self.rating is None:
            return f"{self.title} has been unmarked as read."
        else:
            self.rating = None
            return f"{self.title} has been unmarked as read and the rating has been removed!"

    def time_to_read(self, page_per_min = 1.83):
        """
        Calculates the time to read a book.

        Parameters:
        page_per_min (float): Pages per minute, defaults to 1.83

        Returns:
        float: The time in hours
        """
        minutes = self.page_count / page_per_min
        hours = minutes / 60
        return hours
    
    #################### RATING FUNCTIONS ####################

    def update_rating(self, rating):
        """
        Used to update a rating of Book.

        Parameters:
        rating (float): New rating of Book

        Returns:
        str: If read == false, tell user to read Book
        str: Else: String with new rating
        """
        if not self.read:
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
        """
        Checks if a book has been read.
        Returns if you have, prompts user to change it.
        """
        if self.rating == None:
            return f"Hmm... it looks like you haven't left a rating for {self.title} yet!"
        else: answer = input(f"You left {self.title} a {self.rating} star rating. Would you like to change it?(Yes or No)\n")
        if answer.lower() == "yes":
            rating = input(f"How many stars would you like to give {self.title}? (from 0-5)\n")
            return self.update_rating(rating)