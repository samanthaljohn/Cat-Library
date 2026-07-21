#I really want a brown fluffy cat named book
#When I get this cat, he/she will be allowed in my library!! :)
from book import Book
from shelf import BookList
import random
#cat class:)
class Cat:
    def __init__(self, name, color, fur):
        self.name = name
        self.color = color
        self.fur = fur
        self.happiness = 5
        self.accessory = ""
    #validates if the cat is the cat that is allowed
    def is_brown_fluffy_cat_named_book(self):
        if self.name.lower() == "book" and self.color.lower() == "brown" and self.fur.lower() == "fluffy":
            return True, (f"YAY! Book the brown fluffy cat is more than welcome to stay in the library.")
        else:
            return False, (f"Sorry. Your cat is NOT named Book and is NOT brown and fluffy. {self.name} is NOT allowed in this library. Please take your cat and leave.")
    #checks happiness:
    def check_happiness(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            if self.happiness == 33:
                return f"{self.happiness}! Book is as happy as can be! Wow! She must really like you."
            elif self.happiness >= 23:
                return f"{self.happiness}. Book is pretty happy... giving her a treat may make her happier, though."
            elif self.happiness >= 13:
                return f"Hm. {self.happiness}... Book... isn't sad... it doesn't seem like she's very happy either..."
            else:
                return f"Oh. {self.happiness}. Book is sad... like really sad. Maybe you should pet her..."
        else: return f"You don't know {self.name} very well so it's hard to tell if they are happy or not..."
    #meow!
    def meow(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            meows = ["*meowwwww*", "*purr*", "*chirp*"]
            return f"Book says: {random.choice(meows)}"
        else:
            return f"{self.name} makes a sound... it's not nearly as cute as Book's meows though."
    #when given a valid cat (book), you can pet it!
    def pet(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            sleeping_chance = random.random()
            if sleeping_chance >= 0.75:
                return f"Book is asleep... but you pet her anyway. She's too cute not to!"
            if self.happiness < 33: #33 is the max happiness (as per soren's idea)
                self.happiness = self.happiness + 1
            else: return "You pet Book! But she is already as happy as she can be!"
            if self.happiness >= 25:
                return f"You pet Book! {self.meow()}. Oh! I think she likes you!"
            return "You pet Book! That made her happier!"
        else:
            return f"...that isn't Book... you probably shouldn't pet {self.name}..."
    #give the cat a book!
    def give_book(self, book):
        if self.is_brown_fluffy_cat_named_book()[0]:
            if book.read == False:
                return f"You gave Book a book! It looks like you haven't read {book.title}... maybe she can tell you about it!"
            return f"You gave Book a book! I think she likes {book.title}!"
        else:
            return f"Hmm... I don't think {self.name} knows how to read... maybe try giving {book.title} to Book?"
    #have Book recommend a Book!
    def recommend_book(self, booklist):
        if self.is_brown_fluffy_cat_named_book()[0]:
            #make sure that the booklist is a booklist object!
            if isinstance(booklist, BookList):
                if not booklist.booklist:
                    return f"Book wanted to recommend a book but the BookList is empty!!"
                book = random.choice(booklist.list) #get a random book object
                return f"Book thinks you should read {book.title}!"
            else: return f"Book needs a BookList to make her recommendation!"
        else: return f"{self.name} can't recommend books... try asking Book!"
    #feed the cat:)
    def give_treat(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            sleeping_chance = random.random()
            if sleeping_chance >= 0.75:
                return f"Book is asleep... save your treat for when she wakes up!"
            return f"Awe! Book likes treats!"
        else:
            return f"Maybe you should save your treats for Book..."
    #where is book?
    def where_is_book(self):
        chance = random.random()
        if chance >= 0.75:
            nap_spots = ["on an empty shelf", "under the front desk", "in a sunny spot", "on an open book", "in her pink cat bed"]
            return f"Awe! Book is taking a nap {random.choice(nap_spots)}!"
        elif chance >= 0.50:
            play = ["with her green ball", "on her pink cat tree", "with a typewriter", "with the pages of a book"]
            return f"Book is playing {random.choice(play)}! You should play with her!"
        else:
            return None
    #put accessories on Book:))) aweeee
    def accessorize(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            accessories = ["pink bow", "green mittens", "reading glasses", "jewel collar", "pearl collar", "little sweater"]
            accessory = random.choice(accessories)
            answer = input(f"Book seems to like her {accessory}... do you want to accessorize book? (Yes or No?) \n")
            if answer.lower() == "yes":
                return f"AWE! Book looks so cute in her {accessory}!!"
            else: return f"Oh... okay..."
        else: return f"{self.name} probably shouldn't wear Book's accessories..."
    #book mail (used for random chance that book leaves a note)
    def book_mail(self):
        if self.is_brown_fluffy_cat_named_book()[0]:
            if self.happiness >= 25:
                return "You find a tiny note written in pawprint scribbles: 'Thank you for loving me. - Book 🐾'"
            elif self.happiness >= 15:
                return "It looks like Book wants to tell you something! I wonder what it is..."
            else:
                return "Book looks like she's not in the mood to talk right now..."
        else:
            return f"{self.name} can't write... why would they leave you mail...?"
    
cat = Cat("Book", "Brown", "Fluffy")
print(cat.book_mail())
for i in range(35):
    print(cat.pet())
print(cat.check_happiness())
print(cat.book_mail())
# OH
# MY
# GU
# LAY
# I
# LOVE
# YOU
# AND
# BOOK
# !!!