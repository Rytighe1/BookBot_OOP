# report.py
class ReportGenerator:
    def __init__(self, book):
        self.book = book

    def print_report(self):
        print(f"--- Begin report of {self.book.title()} ---\n")

        print(f"{self.book.word_count()} words found in the document\n")

        print("--- Character Frequencies ---")
        char_freqs = self.book.char_frequencies()

        for char, count in sorted(char_freqs.items(), key=lambda x: x[1], reverse=True):
            print(f"{char}: {count}")
        
        print("\n--- End report ---")
