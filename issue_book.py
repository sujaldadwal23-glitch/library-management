from utils import book,issued_books
import utils
def issue_book():
    student=input("enter the  student name :").upper()
    book_name=input("enter the book name you want to issue  :  ").upper()
    book_copy=int(input("enter the no. of copies you want to issue  :  "))
    utils.issue_day=int(input(" for how many days you want the book to be issued to you  :  "))
    if book_name in book:
        
        if book_copy>book[book_name]:
              print(f"only these copies are left {book[book_name]}")
              return
          
          
         
        book[book_name]-=book_copy
        if book[book_name]==0:  #
            del book[book_name]
            
        issued_books[book_name]={
            "student":student,
            "copies":book_copy,
            "days":utils.issue_day
            }
            
            

        print(f"the book you issued is {book_name},{book.get(book_name,0)}  and only copies are left now ")
    else:
        print("sorry the book is not available")
