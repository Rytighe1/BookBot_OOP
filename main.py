import os
from collections import Counter

#Object Oriented BookBot
#Takes a .txt file of a manuscript and generates
#a report with metrics on word count, char occurrence, etc. 

#Define Book Class
#Input is filepath
#Returns the file as a string
class Book:
    def __init__(self, path):
        self.path = path
        self._text = None
        self._word_count = None
        self._char_count = None

#load method where input is the book class with file path
#and ouput is the file as a text string. 

    def load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            self._text = f.read()

#Method to return the number of words in the self._text string. 

    def word_count(self):
        if self._text is None:
            raise Exception("Book must be loaded first.")
        
        if self._word_count is None:
            self._word_count = len(self._text.split())

        return self._word_count
    
#Method to return the character count of the self._text string object. 

    def char_frequencies(self):
        if self._text is None:
            raise Exception("Book must be loaded first.")
        
        if self._char_count is None:
            filtered = [c.lower() for c in self._text if c.isalpha()]
            self._char_count = Counter(filtered)

        return self._char_count
    
    def title(self):
        return os.path.basename(self.path)
    
#Create another class for the Report Generator

class ReportGenerator:
    def __init__(self, book):
        self.book = book

    def print_report(self):
        print(f"--- Begin report of {self.book.title()} ---\n")

        print(f"{self.book.word_count()} words found in the document\n")

        print("--- Character Frequencies ---")
        char_freqs = self.book.char_frequencies()

        for char, count in sorted(char_freqs.items(), key=lambda x: x[1], reverse = True):
            print(f"{char}: {count}")
        
        print("\n--- End report ---")

#Create a BookBot class to run the classes and methods given a book file path. 

class BookBot:
    def __init__(self, book_path):
        self.book = Book(book_path)
        self.reporter = ReportGenerator(self.book)

    def run(self):
        self.book.load()
        self.reporter.print_report()

#Run the classes

if __name__ == "__main__":
    bot = BookBot("books/frankenstein.txt")
    bot.run()

        


    
        
