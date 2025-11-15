from book import Book
from report import ReportGenerator

#Create a BookBot class to run the classes and methods given a book file path. 

class BookBot:
    def __init__(self, book_path):
        self.book = Book(book_path)
        self.reporter = ReportGenerator(self.book)

    def run(self):
        self.book.load()
        self.reporter.print_report()