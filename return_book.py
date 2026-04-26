from utils import book,issued_books
import utils

def return_book():
    
    book_name=input("enter the name of the book you want to return ").upper()
   
    if book_name in issued_books:
        student = issued_books[book_name]["student"]
        copies = issued_books[book_name]["copies"]
        issue_days = issued_books[book_name]["days"]

        return_days = int(input("enter after how many days the book has been returned : "))

        fine(issue_days, return_days)

        if book_name in book:
            book[book_name] += copies
        else:
            book[book_name] = copies

        del issued_books[book_name]

        print(f"{student} has successfully returned = {book_name}")

    else:
        print("book is not issued to anyone ")
        
       
def fine(issue_days,return_days):
    
    if return_days<=issue_days:
        print("no fine is imposed")
        return 0    
    else:                                 
        rate=(return_days-issue_days)*10                    
        print("fine = ",rate)                
        return rate