#importing my classed from the files
from book import Book
from shelf import BookList, Shelf
from cat import Cat

#this is my interactive portion of the code, its going to be set up as a loop of some sort
def main():
    answer = input("Hello! Welcome to Samantha's library... there is a lot to do here. Would you like to know what can be done?")
    if answer.lower() == "no":
        print("Sorry to hear that! Have a nice day!")
    elif answer.lower() == "yes":
        choice = input("""What would you like to do?
                       A - Ask about books
                       C - Create list""")
    else:
        print("Hmm... I'm not sure what you mean...")

if __name__ == "__main__":
    main()

