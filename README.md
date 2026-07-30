# 🐱📚 Cat-Library

A Python library management system initially intended for organizing your personal book collection — complete with books, shelves, bookcases, and wishlists — plus a very important bonus feature: **Book**, a brown, fluffy, resident library cat who judges your reading habits and occasionally leaves you notes.

This project was built as my final project for **CS 111 (Intro to Programming)** in my freshman year at Brigham Young University.

## Overview

Cat-Library models a real library's structure using a small hierarchy of classes:

- **`Book`** — a single book, with title, author, genre, page count, read status, and an optional 0–5 star rating.
- **`BookList`** — a general-purpose list of `Book` objects (used for things like wishlists), with search and stats helpers.
- **`Shelf`** — a `BookList` subclass with a fixed capacity (15 books) and position-based shelving/unshelving.
- **`Case`** — a bookcase made up of multiple `Shelf` objects.
- **`Library`** — the top-level collection, holding both loose books and organized `Case`s.
- **`Cat`** — Book, the library cat. A brown, fluffy cat literally named "Book" gets full library access and privileges (petting, treats, recommendations, and the occasional secret note).

## Features

- **Book tracking** — mark books as read/unread, rate them, and estimate reading time based on personal pages-per-minute.
- **List & shelf management** — add or remove books, search by author or genre, and calculate the average page count across a list.
- **Shelving with structure** — shelves cap out at 15 books and support inserting/removing at a specific position, not just the end.
- **A cat with moods** — Book has a happiness meter that responds to petting, treats, and attention, with different reactions depending on how happy she is.

## Project Structure

```
Cat-Library/
├── book.py       # Book class
├── shelf.py      # BookList and Shelf classes
├── case.py       # Case class (a collection of Shelves)
├── library.py    # Library class (the full collection)
├── cat.py        # Cat class (Book, the library cat)
└── main.py       # Interactive entry point
```

## Getting Started

This project has no dependencies. There is a provided, small interactive session that demonstrates some of the available features as an example of how this might be used. Simply clone the repo and run the interactive prompt:

```bash
git clone https://github.com/samanthaljohn/Cat-Library.git
cd Cat-Library
python main.py
```

You can also import and play with individual classes directly, for example:

```python
from book import Book
from cat import Cat

hunger_games = Book("Hunger Games", "Suzanne Collins", "Fiction", 374)
book_the_cat = Cat("Book", "Brown", "Fluffy")

print(book_the_cat.give_book(hunger_games))
print(book_the_cat.pet())
```

## Book the Library Cat

This project was my "Free Coding Project," in which I had to spend a number of hours in order to get full credit. I finished the main library features much earlier than expected, leaving me with time to fill. As a result, Book started as a silly means to an end and ultimately became a full class with her own state (happiness), behavior (petting, treats, naps), and some hidden Easter eggs, too. It became a fun way to practice OOP and more of my basic programming skills. I ended up enjoying this project and class so much that I became a TA the following semester (and still am as of the beginning of my junior year).

As a real-life cat lover, I currently have a black cat named Nox, and hope to someday have an actual fluffy brown cat named Book to reside in my future home library! 
