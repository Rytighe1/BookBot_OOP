from bookbot import BookBot

#Object Oriented BookBot
#Takes a .txt file of a manuscript and generates
#a report with metrics on word count, char occurrence, etc. 

#Run the classes

if __name__ == "__main__":
    bot = BookBot("books/frankenstein.txt")
    bot.run()

        


    
        
