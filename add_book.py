from utils import book
def add_book():
   
    book_name=input("enter book name  : ").upper()
    copies = int(input("number of copies :  "))
    if book_name in book:
        book[book_name]+=copies
    else:
        book[book_name]=copies    
    
    print(book)


